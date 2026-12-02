# gui.prb_control.entities.battle_session.legacy.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.prb_control.entities.battle_session.legacy.entity
- **Objects:** 167
- **Updated:** 2026-12-02 11:15:18

## Objects

### gui.prb_control.entities.battle_session.legacy.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/battle_session/legacy/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "AutoInvitesNotifier", 
    "BattleSessionEntity", 
    "BattleSessionEntryPoint", 
    "BattleSessionLimits", 
    "BattleSessionListEntryPoint", 
    "BattleSessionPermissions", 
    "FUNCTIONAL_FLAG", 
    "I18N_SYSTEM_MESSAGES", 
    "ILobbyContext", 
    "JoinLegacyModeCtx", 
    "LegacyEntity", 
    "LegacyEntryPoint", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_ROLE", 
    "PREBATTLE_ROSTER", 
    "PREBATTLE_SETTING_NAME", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "REQUEST_TYPE", 
    "SelectResult", 
    "SetPlayerStateCtx", 
    "SoftException", 
    "SystemMessages", 
    "dependency", 
    "g_eventDispatcher", 
    "i18n", 
    "prb_getters", 
    "prb_items", 
    "vehicleAmmoCheck"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_AutoInvitesNotifier__doNotify", 
    "_AutoInvitesNotifier__pe_onPrbAutoInvitesChanged", 
    "canAcceptInvite", 
    "fini", 
    "getInvite", 
    "getNotified", 
    "hasInvite", 
    "lobbyContext", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier._AutoInvitesNotifier__doNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier._AutoInvitesNotifier__pe_onPrbAutoInvitesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier.canAcceptInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier.getInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier.getNotified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier.hasInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_goToHangar", 
    "_setPlayerReady", 
    "doAction", 
    "doSelectAction", 
    "fini", 
    "getQueueType", 
    "getRoles", 
    "getRosters", 
    "getTeamLimits", 
    "init", 
    "isGUIProcessed", 
    "prb_onPlayerRosterChanged", 
    "prb_onPlayerStateChanged", 
    "prb_onRosterReceived", 
    "prb_onSettingUpdated", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity._goToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity._setPlayerReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.getRoles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.getRosters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.getTeamLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.isGUIProcessed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.prb_onPlayerRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID, prevRoster, roster, actorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.prb_onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID, roster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.prb_onRosterReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.prb_onSettingUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "create", 
    "join", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionLimits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.limits.LimitsCollection"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionListEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "create", 
    "isVisualOnly", 
    "join", 
    "makeDefCtx"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionListEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.BattleSessionListEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionListEntryPoint.isVisualOnly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.BattleSessionListEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionListEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.BattleSessionListEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionListEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.BattleSessionListEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_canAddPlayers", 
    "canAssignToTeam", 
    "canExitFromQueue", 
    "canSendInvite", 
    "isCreator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionPermissions._canAddPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.BattleSessionPermissions"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionPermissions.canAssignToTeam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.BattleSessionPermissions"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionPermissions.canExitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.BattleSessionPermissions"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionPermissions.canSendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.BattleSessionPermissions"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.BattleSessionPermissions.isCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, roles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.BattleSessionPermissions"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1494, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "ACHIEVEMENTS_SERVER_ERROR", 
    "ACTIONACHIEVEMENTS_TITLE", 
    "ACTIONACHIEVEMENT_TITLE", 
    "ADD_TANKMAN_SKILLS_SERVER_ERROR", 
    "ADD_TANKMAN_SKILLS_SUCCESS", 
    "ADD_TANKMAN_SKILL_INVALID_VEHICLE", 
    "ADD_TANKMAN_SKILL_SERVER_ERROR", 
    "ADD_TANKMAN_SKILL_SUCCESS", 
    "ADD_TANKMAN_SKILL_VEHICLE_LOCKED", 
    "ADD_TANKMAN_SKILL_VEHICLE_NEED_REPAIR", 
    "ALL_ENUM", 
    "ANOTHER_PERIPHERY", 
    "ARENA_START_ERRORS_JOIN_ACCOUNT_LOCK", 
    "ARENA_START_ERRORS_JOIN_CANNOT_CREATE", 
    "ARENA_START_ERRORS_JOIN_COOLDOWN", 
    "ARENA_START_ERRORS_JOIN_EVENT_DISABLED", 
    "ARENA_START_ERRORS_JOIN_NOT_FOUND", 
    "ARENA_START_ERRORS_JOIN_NO_READYVEHICLE", 
    "ARENA_START_ERRORS_JOIN_NO_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_PRIVACY", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FAILURE", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FULL", 
    "ARENA_START_ERRORS_JOIN_TEAM_IS_FULL", 
    "ARENA_START_ERRORS_JOIN_TIME_OUT", 
    "ARENA_START_ERRORS_JOIN_WRONG_ACCOUNT_TYPE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARENA_STATE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARGS", 
    "ARENA_START_ERRORS_JOIN_WRONG_BATTLE_ID", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_KNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_UNKNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE_LVL", 
    "ARENA_START_ERRORS_KICK_ARENA_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_AVATAR_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_BASEAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CELLAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CREATOR_LEFT", 
    "ARENA_START_ERRORS_KICK_FINISHED", 
    "ARENA_START_ERRORS_KICK_PLAYERKICK", 
    "ARENA_START_ERRORS_KICK_PREBATTLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_TIMEOUT", 
    "ARENA_START_ERRORS_KICK_UNKNOWN_FAILURE", 
    "ARENA_START_ERRORS_KICK_VEHICLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_PRB_KICK_TIMEOUT", 
    "ARTEFACT_APPLY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_APPLY_INVALID_VEHICLE", 
    "ARTEFACT_APPLY_MONEY_SUCCESS", 
    "ARTEFACT_APPLY_SERVER_ERROR", 
    "ARTEFACT_APPLY_SUCCESS", 
    "ARTEFACT_APPLY_VEHICLE_LOCKED", 
    "ARTEFACT_APPLY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_BUY_INVALID_MODULE", 
    "ARTEFACT_BUY_INVALID_VEHICLE", 
    "ARTEFACT_BUY_NOT_ENOUGH_CREDITS", 
    "ARTEFACT_BUY_NOT_ENOUGH_CRYSTAL", 
    "ARTEFACT_BUY_NOT_ENOUGH_EVENTCOIN", 
    "ARTEFACT_BUY_NOT_ENOUGH_GOLD", 
    "ARTEFACT_BUY_SERVER_ERROR", 
    "ARTEFACT_BUY_SERVER_ERROR_CENTERDOWN", 
    "ARTEFACT_BUY_SUCCESS", 
    "ARTEFACT_BUY_VEHICLE_LOCKED", 
    "ARTEFACT_BUY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_WALLET_NOT_AVAILABLE", 
    "ARTEFACT_DECONSTRUCTINGMULT_SUCCESS", 
    "ARTEFACT_DECONSTRUCTING_INVALID_MODULE", 
    "ARTEFACT_DECONSTRUCTING_SERVER_ERROR", 
    "ARTEFACT_DECONSTRUCTING_SUCCESS", 
    "ARTEFACT_DEMOUNT_ERROR_NOT_ENOUGH_RESOURCES", 
    "ARTEFACT_DESTROY_INVALID_VEHICLE", 
    "ARTEFACT_DESTROY_SERVER_ERROR", 
    "ARTEFACT_DESTROY_SUCCESS", 
    "ARTEFACT_DESTROY_VEHICLE_LOCKED", 
    "ARTEFACT_DESTROY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_DEMOUNT_KIT_SUCCESS", 
    "ARTEFACT_REMOVE_INCOMPATIBLEEQS", 
    "ARTEFACT_REMOVE_INVALID_VEHICLE", 
    "ARTEFACT_REMOVE_MONEY_SUCCESS", 
    "ARTEFACT_REMOVE_SERVER_ERROR", 
    "ARTEFACT_REMOVE_SUCCESS", 
    "ARTEFACT_REMOVE_VEHICLE_LOCKED", 
    "ARTEFACT_REMOVE_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_WOT_PLUS_SUCCESS", 
    "ARTEFACT_SELL_INVALID_MODULE", 
    "ARTEFACT_SELL_SERVER_ERROR", 
    "ARTEFACT_SELL_SUCCESS", 
    "ARTEFACT_UPGRADE_SERVER_ERROR", 
    "ARTEFACT_UPGRADE_SUCCESS", 
    "ARTEFACT_UPGRADE_SUCCESS_ANALOGWASDEMOUNTED", 
    "ARTEFACT_UPGRADE_VEHICLE_NEED_REPAIR", 
    "BADGES_SELECT_SERVER_ERROR", 
    "BADGES_SELECT_SERVER_ERROR_COOLDOWN", 
    "BATTLEABILITIES_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_NOT_ENOUGH_MONEY", 
    "BATTLEBOOSTERS_APPLY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_BUY_CREDITS_ERROR", 
    "BATTLEBOOSTER_BUY_CRYSTAL_ERROR", 
    "BATTLEBOOSTER_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "BATTLEBOOSTER_BUY_EVENTCOIN_ERROR", 
    "BATTLEBOOSTER_BUY_GOLD_ERROR", 
    "BATTLEBOOSTER_BUY_INVALID_MODULE", 
    "BATTLEBOOSTER_BUY_INVALID_VEHICLE", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CRYSTAL", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_EVENTCOIN", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BATTLEBOOSTER_BUY_SUCCESS", 
    "BATTLEBOOSTER_BUY_VEHICLE_LOCKED", 
    "BATTLEBOOSTER_BUY_VEHICLE_NEED_REPAIR", 
    "BATTLEBOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_SELL_SERVER_ERROR", 
    "BATTLEBOOSTER_SELL_SUCCESS", 
    "BATTLEPASSH_GAMEMODEENABLED_HEADER", 
    "BATTLEPASSH_SEASONEND_TEXT", 
    "BATTLEPASSH_SWITCH_DISABLE_BODY", 
    "BATTLEPASSH_SWITCH_DISABLE_TITLE", 
    "BATTLEPASSH_SWITCH_ENABLED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_TITLE", 
    "BATTLEPASSLEVELS_BUY_SERVER_ERROR", 
    "BATTLEPASS_ACTIVATECHAPTER_SUCCESS", 
    "BATTLEPASS_BUY_SERVER_ERROR", 
    "BATTLEPASS_EXTRAFINISH_BODY", 
    "BATTLEPASS_EXTRAFINISH_HEADER", 
    "BATTLEPASS_EXTRASTARTED_BODY", 
    "BATTLEPASS_EXTRASTARTED_HEADER", 
    "BATTLEPASS_EXTRAWILLENDSOON_BODY", 
    "BATTLEPASS_EXTRAWILLENDSOON_HEADER", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_22", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_27", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_37", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_43", 
    "BATTLEPASS_GAMEMODEENABLED_HEADER", 
    "BATTLEPASS_REWARDCHOICE_ERROR", 
    "BATTLEPASS_SEASONEND_TEXT", 
    "BATTLEPASS_SWITCHCHAPTER_ERROR", 
    "BATTLEPASS_SWITCHCHAPTER_REMINDER", 
    "BATTLEPASS_SWITCHCHAPTER_SUCCESS", 
    "BATTLEPASS_SWITCH_DISABLE_BATTLE_ROYALE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_RANKED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_RANKED_BODY", 
    "BATTLEPASS_SWITCH_PAUSE_BODY", 
    "BATTLEPASS_SWITCH_STARTED_BODY", 
    "BATTLEPASS_SWITCH_STARTED_TITLE", 
    "BATTLERESULTS_SHARING_SUCCESS", 
    "BATTLESESSION_ERROR_ADDOBSERVER", 
    "BATTLESESSION_ERROR_ADDPLAYER", 
    "BATTLESESSION_ERROR_INSUFFICIENTROLE", 
    "BATTLESESSION_ERROR_LIMITS", 
    "BATTLESESSION_KICKEDFROMQUEUE", 
    "BATTLESESSION_MEMBERJOINED", 
    "BATTLESESSION_MEMBERLEAVE", 
    "BATTLESESSION_MEMBERNOTREADY", 
    "BATTLESESSION_MEMBEROFFLINE", 
    "BATTLESESSION_MEMBERREADY", 
    "BATTLE_REQUEST_SEND_INVITES", 
    "BLUEPRINTS_CONVERSION_DISABLE", 
    "BLUEPRINTS_CONVERSION_ERROR", 
    "BLUEPRINTS_SWITCH_OFF", 
    "BLUEPRINTS_SWITCH_ON", 
    "BONUSES_BOOSTER_VALUE", 
    "BOOSTER_ACTIVATE_ALREADY_USED", 
    "BOOSTER_ACTIVATE_DISABLED", 
    "BOOSTER_ACTIVATE_EXCEPTION", 
    "BOOSTER_ACTIVATE_NO_BOOSTERS", 
    "BOOSTER_ACTIVATE_SERVER_ERROR", 
    "BOOSTER_ACTIVATE_SUCCESS", 
    "BOOSTER_ACTIVATE_WRONG_ARGS", 
    "BOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BOOSTER_BUY_SERVER_ERROR", 
    "BOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_BUY_SUCCESS", 
    "BOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BOOSTER_SELL_SERVER_ERROR", 
    "BOOSTER_SELL_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_SELL_SUCCESS", 
    "BUTTONS_GOTOPOLL", 
    "BUY_AND_EQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_EQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_EQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_EQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_EQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_EQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_AND_REEQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_REEQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_REEQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_SPACE", 
    "BUY_AND_REEQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_REEQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_REEQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_FREE_VEHICLE_LIMIT_ERROR", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_CREDITS", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_GOLD", 
    "BUY_TANKMEN_BERTHS_SERVER_ERROR", 
    "BUY_TANKMEN_BERTHS_SUCCESS", 
    "BUY_TANKMEN_BERTHS_WALLET_NOT_AVAILABLE", 
    "BUY_VEHICLE_SLOT_ERROR", 
    "BUY_VEHICLE_SLOT_ERROR2", 
    "CHALLENGES_ACTIVATE_SERVERERROR", 
    "CHALLENGES_ACTIVATE_SUCCESS_TEXT", 
    "CHALLENGES_ACTIVATE_SUCCESS_TITLE", 
    "CHALLENGES_CHALLENGEEND_BUTTON", 
    "CHALLENGES_CHALLENGEEND_TEXT", 
    "CHALLENGES_CHALLENGEEND_TITLE", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_HEADER", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_TEXT", 
    "CHALLENGES_FORMATTER_SPENT_CREDITS", 
    "CHALLENGES_FORMATTER_SPENT_CRYSTAL", 
    "CHALLENGES_FORMATTER_SPENT_GOLD", 
    "CHALLENGES_RESTART_FREE_TEXT", 
    "CHALLENGES_RESTART_FREE_TITLE", 
    "CHALLENGES_RESTART_PAID_TITLE", 
    "CHALLENGES_RESTART_SERVERERROR", 
    "CHALLENGES_SERVERERROR_COOLDOWN", 
    "CHALLENGES_SURRENDER_SERVERERROR", 
    "CHALLENGES_SURRENDER_SUCCESS_TEXT", 
    "CHANGE_TANKMAN_ROLE_FORBIDDEN", 
    "CHANGE_TANKMAN_ROLE_INVALID_ROLE", 
    "CHANGE_TANKMAN_ROLE_INVALID_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_CREDITS", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_GOLD", 
    "CHANGE_TANKMAN_ROLE_NO_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_SERVER_ERROR", 
    "CHANGE_TANKMAN_ROLE_SLOT_IS_TAKEN", 
    "CHANGE_TANKMAN_ROLE_WALLET_NOT_AVAILABLE", 
    "CHARGE_CREDITS_ERROR", 
    "CHARGE_CREDITS_ERROR_CREDITS", 
    "CHARGE_CREDITS_ERROR_GOLD", 
    "CHARGE_INVENTORY_ERROR", 
    "CHARGE_MONEY_SPENT", 
    "CHARGE_SERVER_ERROR", 
    "CHARGE_SERVER_ERROR_SAVE", 
    "CHARGE_SUCCESS", 
    "CHARGE_SUCCESS_SAVE", 
    "CHECKOUT_ERROR", 
    "CLANS_ISCLANPROFILEDISABLED", 
    "CLANS_NOTIFICATIONS_ACCEPT", 
    "CLANS_NOTIFICATIONS_ALREADYINVITESENT", 
    "CLANS_NOTIFICATIONS_DECLINE", 
    "CLANS_NOTIFICATIONS_FROM", 
    "CLANS_NOTIFICATIONS_INFO", 
    "CLANS_NOTIFICATIONS_INVITE", 
    "CLANS_NOTIFICATIONS_INVITEACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITEDECLINED", 
    "CLANS_NOTIFICATIONS_INVITES", 
    "CLANS_NOTIFICATIONS_INVITESENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESENT", 
    "CLANS_NOTIFICATIONS_INVITESSENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESSENT", 
    "CLANS_NOTIFICATIONS_INVITES_TURNOFF", 
    "CLANS_NOTIFICATIONS_INVITES_WATCHINVITES", 
    "CLANS_NOTIFICATIONS_INVITE_ACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITE_DECLINED", 
    "CLANS_NOTIFICATIONS_INVITE_EXPIRED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPACCEPTED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPDECLINED", 
    "CLANS_NOTIFICATIONS_REQUEST", 
    "CLANS_NOTIFICATIONS_REQUESTS", 
    "CLANS_NOTIFICATIONS_REQUESTSENT", 
    "CLANS_NOTIFICATIONS_REQUESTS_WATCHREQUESTS", 
    "CLANS_NOTIFICATIONS_REQUEST_ACCEPTED", 
    "CLANS_NOTIFICATIONS_REQUEST_DECLINED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_ALREADY_INVITED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_COOLDOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_UNKNOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_BANNED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_IN_CLAN_ALREADY", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_NOT_IN_CLAN", 
    "CLANS_REQUEST_ERRORS_APPLICATION_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_APPLICATION_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_BAD_REQUEST", 
    "CLANS_REQUEST_ERRORS_CANT_SEND_INVITES", 
    "CLANS_REQUEST_ERRORS_CLAN_CONSCRIPTION_CLOSED", 
    "CLANS_REQUEST_ERRORS_CLAN_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_CLAN_HAS_NOT_FREE_SPACE", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_DISBANDED", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_FULL", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_DEFAULT", 
    "CLANS_REQUEST_ERRORS_EXPORTER_ERROR_WAS_OCCURRED", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN_ACCOUNT_TYPE", 
    "CLANS_REQUEST_ERRORS_GLOBAL_MAP_ERROR_WAS_OCCURRED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES.getRankedNotificationBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, extra, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES.getWalletStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES.prebattle_request_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES.unit_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES.unit_notification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES.unit_notification_divisiontype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES.unit_warnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES.unitbrowser_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.JoinLegacyModeCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getBonusType", 
    "getID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.battle_session.legacy.entity.JoinLegacyModeCtx.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.JoinLegacyModeCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.battle_session.legacy.entity.JoinLegacyModeCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.JoinLegacyModeCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "_createActionsValidator", 
    "_getPlayersStateStats", 
    "_getRoleByDatabaseID", 
    "_processValidationResult", 
    "_setPlayerNotReady", 
    "_setPlayerReady", 
    "_setTeamNotReady", 
    "_setTeamReady", 
    "assign", 
    "fini", 
    "getBonusType", 
    "getConfirmDialogMeta", 
    "getEntityType", 
    "getID", 
    "getLimits", 
    "getPermissions", 
    "getPlayerInfo", 
    "getPlayerInfoByDbID", 
    "getPlayerTeam", 
    "getProps", 
    "getRoles", 
    "getRosterKey", 
    "getSettings", 
    "getTeamState", 
    "hasLockedState", 
    "init", 
    "isCommander", 
    "isPlayerJoined", 
    "kickPlayer", 
    "leave", 
    "prb_onKickedFromQueue", 
    "prb_onPlayerAdded", 
    "prb_onPlayerRemoved", 
    "prb_onPlayerRosterChanged", 
    "prb_onPlayerStateChanged", 
    "prb_onPropertyUpdated", 
    "prb_onRosterReceived", 
    "prb_onSettingUpdated", 
    "prb_onTeamStatesReceived", 
    "resetPlayerState", 
    "sendInvites", 
    "setLimits", 
    "setPlayerState", 
    "setTeamState", 
    "swapTeams"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity._LegacyEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity._getPlayersStateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rosterKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity._getRoleByDatabaseID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity._processValidationResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity._setPlayerNotReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity._setPlayerReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity._setTeamNotReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity._setTeamReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.assign

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getPlayerInfoByDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getPlayerTeam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getRoles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getRosterKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getTeamState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.isCommander

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.isPlayerJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.kickPlayer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.prb_onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.prb_onPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID, roster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.prb_onPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID, roster, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.prb_onPlayerRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID, prevRoster, roster, actorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.prb_onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID, roster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.prb_onPropertyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, propertyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.prb_onRosterReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.prb_onSettingUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.prb_onTeamStatesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.resetPlayerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.sendInvites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.setLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, limits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.setPlayerState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.setTeamState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.swapTeams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "create", 
    "join", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.LegacyEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.LegacyEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.PREBATTLE_ROLE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ASSIGNMENT_1", 
    "ASSIGNMENT_1_2", 
    "ASSIGNMENT_2", 
    "CHANGE_ARENA", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_GAMEPLAYSMASK", 
    "INVITE", 
    "KICK_1", 
    "KICK_2", 
    "OPEN_CLOSE", 
    "SEE_1", 
    "SEE_2", 
    "SELF_ASSIGNMENT_1", 
    "SELF_ASSIGNMENT_2", 
    "SQUAD_CREATOR", 
    "SQUAD_DEFAULT", 
    "TEAM_READY_1", 
    "TEAM_READY_2", 
    "TRAINING_CREATOR", 
    "TRAINING_DEFAULT"
  ], 
  "bases": []
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.PREBATTLE_ROSTER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "ASSIGNED", 
    "ASSIGNED_IN_TEAM1", 
    "ASSIGNED_IN_TEAM2", 
    "PREBATTLE_RANGES", 
    "UNASSIGNED", 
    "UNASSIGNED_IN_TEAM1", 
    "UNASSIGNED_IN_TEAM2", 
    "UNKNOWN", 
    "getRange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.PREBATTLE_ROSTER.getRange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.PREBATTLE_ROSTER"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.PREBATTLE_SETTING_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "ARENA_TYPE_ID", 
    "ARENA_VOIP_CHANNELS", 
    "BATTLES_LIMIT", 
    "BATTLE_TYPE", 
    "COMMENT", 
    "CREATOR", 
    "CURRENT_USER_STATUS", 
    "DEFAULT_ROSTER", 
    "DESTROY_IF_CREATOR_OUT", 
    "DIVISION", 
    "EXTRA_DATA", 
    "IS_OPENED", 
    "LIMITS", 
    "ROUND_LENGTH", 
    "START_TIME", 
    "SWITCH_TEAMS", 
    "VEHICLE_LOCK_MODE", 
    "WINNER_IF_DRAW", 
    "WINS_LIMIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.REQUEST_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.battle_session.legacy.entity.SelectResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SelectResult(isProcessed, newEntry)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isProcessed", 
    "newEntry"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.SelectResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.SelectResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SelectResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.SelectResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SelectResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.SelectResult.isProcessed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.SelectResult.newEntry

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_SetPlayerStateCtx__errorString", 
    "_SetPlayerStateCtx__isInitial", 
    "_SetPlayerStateCtx__isReadyState", 
    "doVehicleValidation", 
    "getLastErrorString", 
    "getRequestType", 
    "getVehicleInventoryID", 
    "isInitial", 
    "isReadyState", 
    "onResponseReceived", 
    "setErrorString", 
    "silently"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx.doVehicleValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx.getLastErrorString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx.isInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx.isReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx.onResponseReceived

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx.setErrorString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.entity.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.battle_session.legacy.entity.vehicleAmmoCheck

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.prb_control.entities.battle_session.legacy.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.PREBATTLE_ROSTER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.entity.PREBATTLE_ROSTER - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.PREBATTLE_ROSTER.getRange (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **INHERITS** -> gui.prb_control.entities.base.legacy.entity._LegacyEntity (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.swapTeams (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity._setPlayerNotReady (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.prb_onPropertyUpdated (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.kickPlayer (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.prb_onPlayerAdded (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity._setTeamReady (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity._getRoleByDatabaseID (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.prb_onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.prb_onSettingUpdated (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getLimits (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getTeamState (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.prb_onPlayerRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.init (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.prb_onPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity._processValidationResult (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.setTeamState (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.prb_onRosterReceived (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getBonusType (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getPlayerInfoByDbID (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity._setPlayerReady (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.setPlayerState (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getPlayerInfo (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.isPlayerJoined (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.resetPlayerState (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.setLimits (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity._getPlayersStateStats (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getRoles (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getSettings (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.prb_onPlayerStateChanged (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getID (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getPlayerTeam (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.sendInvites (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getProps (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.isCommander (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.getRosterKey (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.prb_onTeamStatesReceived (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity._setTeamNotReady (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.LegacyEntity.assign (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.prb_control.entities.battle_session.legacy.entity.SelectResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.SelectResult._make (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.SelectResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.battle_session.legacy.entity.SelectResult.isProcessed (Runtime property descriptor)
- gui.prb_control.entities.battle_session.legacy.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.SelectResult._replace (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.SelectResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.SelectResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.battle_session.legacy.entity.SelectResult.newEntry (Runtime property descriptor)
- gui.prb_control.entities.battle_session.legacy.entity - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.prb_control.entities.battle_session.legacy.entity.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity - **INHERITS** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.prb_onPlayerRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.getRoles (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.prb_onPlayerStateChanged (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.prb_onSettingUpdated (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.getTeamLimits (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.isGUIProcessed (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.doAction (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.init (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.showGUI (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.prb_onRosterReceived (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity._setPlayerReady (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity._goToHangar (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntity.getRosters (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.entity.PREBATTLE_SETTING_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.entity - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.entities.battle_session.legacy.entity.JoinLegacyModeCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.entity.JoinLegacyModeCtx - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.JoinLegacyModeCtx.getBonusType (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.JoinLegacyModeCtx - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.JoinLegacyModeCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx.onResponseReceived (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx.setErrorString (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx.isReadyState (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx.getLastErrorString (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx.doVehicleValidation (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx.getVehicleInventoryID (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.SetPlayerStateCtx.isInitial (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionPermissions - **INHERITS** -> gui.prb_control.entities.base.legacy.permissions.LegacyPermissions (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.BattleSessionPermissions.isCreator (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.BattleSessionPermissions.canExitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.BattleSessionPermissions.canAssignToTeam (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.BattleSessionPermissions._canAddPlayers (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.BattleSessionPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES.all (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.I18N_SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionLimits - **INHERITS** -> gui.prb_control.entities.base.limits.LimitsCollection (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier.stop (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier.hasInvite (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier.canAcceptInvite (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier.getNotified (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier.fini (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier.start (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier._AutoInvitesNotifier__pe_onPrbAutoInvitesChanged (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier.getInvite (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.AutoInvitesNotifier._AutoInvitesNotifier__doNotify (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.battle_session.legacy.entity.REQUEST_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionListEntryPoint - **INHERITS** -> gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionListEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.BattleSessionListEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionListEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.BattleSessionListEntryPoint.isVisualOnly (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionListEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.BattleSessionListEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionListEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.BattleSessionListEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity - **IMPORTS** -> gui.prb_control.items.prb_items (Runtime module namespace reference)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntryPoint - **INHERITS** -> gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.BattleSessionEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_PROPERTY** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.update (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.clear (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_PROPERTY** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.entity.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)