# gui.prb_control.entities.base.legacy.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/gui.prb_control.entities.base.legacy.entity
- **Objects:** 226
- **Updated:** 2026-12-02 11:15:07

## Objects

### gui.prb_control.entities.base.legacy.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/legacy/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BaseLegacyEntity", 
    "BasePrbEntity", 
    "BasePrbEntryPoint", 
    "BigWorld", 
    "CTRL_ENTITY_TYPE", 
    "FUNCTIONAL_FLAG", 
    "ILegacyIntroListener", 
    "ILegacyListener", 
    "ILegacyPermissions", 
    "JoinLegacyModeCtx", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LegacyActionsValidator", 
    "LegacyEntity", 
    "LegacyEntryPoint", 
    "LegacyInitEntity", 
    "LegacyIntroEntity", 
    "LegacyIntroEntryPoint", 
    "LegacyIntroPermissions", 
    "LegacyLimits", 
    "LegacyPermissions", 
    "ListenersCollection", 
    "PREBATTLE_ACCOUNT_STATE", 
    "PREBATTLE_ERRORS", 
    "PREBATTLE_INIT_STEP", 
    "PREBATTLE_RESTRICTION", 
    "PREBATTLE_ROSTER", 
    "PrbCooldownManager", 
    "REQUEST_COOLDOWN", 
    "REQUEST_TYPE", 
    "SoftException", 
    "SystemMessages", 
    "_LegacyEntity", 
    "account_helpers", 
    "decodeRoster", 
    "g_eventDispatcher", 
    "g_playerEvents", 
    "g_prbCtrlEvents", 
    "makePrebattleSettings", 
    "messages", 
    "prb_getters", 
    "prb_items", 
    "rally_dialog_meta", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_getRoleByDatabaseID", 
    "_goToHangar", 
    "exitFromQueue", 
    "fini", 
    "getCtrlType", 
    "getLimits", 
    "getPermissions", 
    "getPlayerInfo", 
    "getPlayerInfoByDbID", 
    "getPlayerTeam", 
    "getPlayersStateStats", 
    "getRoles", 
    "getRosterKey", 
    "getRosters", 
    "getSettings", 
    "getTeamState", 
    "hasGUIPage", 
    "init", 
    "isGUIProcessed"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity._getRoleByDatabaseID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity._goToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getCtrlType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getPlayerInfoByDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getPlayerTeam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getPlayersStateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getRoles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getRosterKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getRosters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getTeamState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.hasGUIPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.isGUIProcessed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_BasePrbEntity__showDefaultDialog", 
    "_createActionsValidator", 
    "_createCooldownManager", 
    "_createScheduler", 
    "_goToHangar", 
    "canDoActionWithoutVehicle", 
    "canInvite", 
    "canKeepMode", 
    "canPlayerDoAction", 
    "canSwitch", 
    "doAction", 
    "doSelectAction", 
    "fini", 
    "getConfirmDialogMeta", 
    "getCtrlType", 
    "getEntityType", 
    "getID", 
    "getIntroType", 
    "getPermissions", 
    "getQueueType", 
    "getRequestCtx", 
    "hasLockedState", 
    "init", 
    "invalidate", 
    "isActive", 
    "isCommander", 
    "isInCoolDown", 
    "isInQueue", 
    "isPlayerJoined", 
    "leave", 
    "rejoin", 
    "request", 
    "resetCoolDown", 
    "resetPlayerState", 
    "restore", 
    "setCoolDown", 
    "showDialog", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator", 
    "gui.prb_control.entities.base.entity.PrbFunctionalFlags"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity._BasePrbEntity__showDefaultDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity._createCooldownManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity._goToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.canDoActionWithoutVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.canInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.canKeepMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.canSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getCtrlType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getIntroType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getRequestCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.isCommander

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.isPlayerJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.rejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.resetCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.resetPlayerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.setCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType, coolDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.showDialog

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "canCreate", 
    "canJoin", 
    "configure", 
    "create", 
    "isVisualOnly", 
    "join", 
    "makeDefCtx", 
    "select", 
    "setAccountsToInvite", 
    "setExtData", 
    "setKeepCurrentView"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.PrbFunctionalFlags"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.canCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.canJoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.isVisualOnly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.setAccountsToInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountsToInvite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.setExtData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.setKeepCurrentView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keepCurrentView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.legacy.entity.CTRL_ENTITY_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "LEGACY", 
    "PREQUEUE", 
    "UNIT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.FUNCTIONAL_FLAG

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.ILegacyIntroListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onLegacyListReceived", 
    "onLegacyRosterReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.entity.ILegacyIntroListener.onLegacyListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyIntroListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.entity.ILegacyIntroListener.onLegacyRosterReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleID, iterator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyIntroListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.entity.ILegacyListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "onPlayerAdded", 
    "onPlayerRemoved", 
    "onPlayerRosterChanged", 
    "onPlayerStateChanged", 
    "onPlayerTeamNumberChanged", 
    "onPropertyUpdated", 
    "onRostersChanged", 
    "onSettingUpdated", 
    "onTeamStatesReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.entity.ILegacyListener.onPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.entity.ILegacyListener.onPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.entity.ILegacyListener.onPlayerRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, actorInfo, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.entity.ILegacyListener.onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, roster, accountInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.entity.ILegacyListener.onPlayerTeamNumberChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.entity.ILegacyListener.onPropertyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, propertyName, propertyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.entity.ILegacyListener.onRostersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, rosters, full)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.entity.ILegacyListener.onSettingUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.entity.ILegacyListener.onTeamStatesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, team1State, team2State)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "canAssignToTeam", 
    "canChangeArena", 
    "canChangeArenaVOIP", 
    "canChangeComment", 
    "canChangeDivision", 
    "canChangeGamePlayMask", 
    "canChangePlayerTeam", 
    "canChangeSetting", 
    "canKick", 
    "canMakeOpenedClosed", 
    "canSetTeamState", 
    "canStartBattle", 
    "isCreator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.permissions.IPrbPermissions"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canAssignToTeam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangeArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyPermissions"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangeArenaVOIP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyPermissions"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangeComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangeDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangeGamePlayMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangePlayerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangeSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canKick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canMakeOpenedClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canSetTeamState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canStartBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyPermissions"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.isCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, roles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.JoinLegacyModeCtx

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

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.JoinLegacyModeCtx.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.JoinLegacyModeCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.JoinLegacyModeCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.JoinLegacyModeCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.prb_control.entities.base.legacy.entity.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity._getPlayersStateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rosterKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity._getRoleByDatabaseID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity._processValidationResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.prb_control.entities.base.legacy.entity.LegacyEntity._setPlayerNotReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity._setPlayerReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity._setTeamNotReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity._setTeamReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.assign

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getPlayerInfoByDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getPlayerTeam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getRoles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getRosterKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getTeamState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.isCommander

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.isPlayerJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.kickPlayer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID, roster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID, roster, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onPlayerRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID, prevRoster, roster, actorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID, roster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onPropertyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, propertyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onRosterReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onSettingUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onTeamStatesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.resetPlayerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.sendInvites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.setLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, limits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.setPlayerState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.setTeamState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.swapTeams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyInitEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_LegacyInitEntity__isPrebattleInited", 
    "fini", 
    "init", 
    "prb_onRosterReceived", 
    "prb_onSettingsReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyInitEntity._LegacyInitEntity__isPrebattleInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyInitEntity"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyInitEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyInitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyInitEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyInitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyInitEntity.prb_onRosterReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyInitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.legacy.entity.LegacyInitEntity.prb_onSettingsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyInitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_onListReceived", 
    "fini", 
    "getConfirmDialogMeta", 
    "getEntityType", 
    "getPermissions", 
    "init", 
    "leave"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity._LegacyEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity._onListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "create", 
    "join", 
    "makeDefCtx", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyIntroPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.LegacyIntroPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyIntroPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.LegacyLimits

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "canAssignToTeam", 
    "canChangeArena", 
    "canChangeArenaVOIP", 
    "canChangeComment", 
    "canChangeGamePlayMask", 
    "canChangePlayerTeam", 
    "canChangeVehicle", 
    "canCreateSquad", 
    "canKick", 
    "canMakeOpenedClosed", 
    "canSendInvite", 
    "canSetTeamState"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canAssignToTeam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canChangeArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyPermissions"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canChangeArenaVOIP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyPermissions"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canChangeComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canChangeGamePlayMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canChangePlayerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canKick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canMakeOpenedClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canSendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canSetTeamState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.entity.ListenersCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_invokeListeners", 
    "_setListenerClass", 
    "addListener", 
    "addMutualListeners", 
    "clear", 
    "getListenersIterator", 
    "hasListener", 
    "removeListener", 
    "resume", 
    "suspend"
  ], 
  "bases": [
    "gui.shared.utils.listeners_collection.IListenersCollection"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.entity.ListenersCollection._invokeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ListenersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.entity.ListenersCollection._setListenerClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listenerClass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ListenersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.entity.ListenersCollection.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ListenersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.entity.ListenersCollection.addMutualListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mutualListeners)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ListenersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.entity.ListenersCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ListenersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.entity.ListenersCollection.getListenersIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ListenersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.entity.ListenersCollection.hasListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ListenersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.entity.ListenersCollection.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ListenersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.entity.ListenersCollection.resume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ListenersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.entity.ListenersCollection.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ListenersCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.entity.PREBATTLE_ACCOUNT_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AFK", 
    "IN_BATTLE", 
    "MAIN_STATE_MASK", 
    "NOT_READY", 
    "OFFLINE", 
    "READY", 
    "UNKNOWN"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.PREBATTLE_ERRORS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "INSUFFICIENT_ROLE", 
    "INVALID_VEHICLE", 
    "OBSERVERS_LIMIT", 
    "ONSLAUGHT_ROSTER_LIMIT", 
    "PLAYERS_LIMIT", 
    "PROHIBITED_ARENA_TYPE", 
    "ROSTER_LIMIT"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.PREBATTLE_INIT_STEP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "INITED", 
    "ROSTERS_RECEIVED", 
    "SETTING_RECEIVED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "CREW_NOT_FULL", 
    "HAS_PLAYER_IN_BATTLE", 
    "LIMIT_AMMO", 
    "LIMIT_AT_SPG", 
    "LIMIT_CLASSES", 
    "LIMIT_CLASS_LEVEL", 
    "LIMIT_COMPONENTS", 
    "LIMIT_HEAVY_TANK", 
    "LIMIT_LEVEL", 
    "LIMIT_LIGHT_TANK", 
    "LIMIT_MAX_COUNT", 
    "LIMIT_MAX_OBSERVERS", 
    "LIMIT_MEDIUM_TANK", 
    "LIMIT_MIN_COUNT", 
    "LIMIT_NATIONS", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_SHELLS", 
    "LIMIT_SPG", 
    "LIMIT_TAGS", 
    "LIMIT_TOTAL_LEVEL", 
    "LIMIT_VEHICLES", 
    "PREVIEW_VEHICLE_IS_PRESENT", 
    "SERVER_LIMITS", 
    "TEAM_IS_IN_QUEUE", 
    "TUTORIAL_NOT_FINISHED", 
    "UNDEFINED", 
    "UNIT_NOT_FULL", 
    "UNSUITABLE_VEHICLE_FOR_BATTLE_ROYALE", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CLASS_LIMITS", 
    "VEHICLE_EPIC_ONLY", 
    "VEHICLE_GROUP_IS_NOT_READY", 
    "VEHICLE_GROUP_MIN", 
    "VEHICLE_GROUP_REQUIRED", 
    "VEHICLE_IGR_RENTALS_IS_OVER", 
    "VEHICLE_INVALID_STATES", 
    "VEHICLE_IN_BATTLE", 
    "VEHICLE_IN_PREMIUM_IGR_ONLY", 
    "VEHICLE_NOT_PRESENT", 
    "VEHICLE_NOT_READY", 
    "VEHICLE_NOT_SUPPORTED", 
    "VEHICLE_RENTALS_IS_OVER", 
    "VEHICLE_ROAMING", 
    "VEHICLE_ROTATION_GROUP_LOCKED", 
    "VEHICLE_TELECOM_RENTALS_IS_OVER", 
    "VEHICLE_WILL_BE_UNLOCKED", 
    "VEHICLE_WOT_PLUS_EXCLUSIVE_UNAVAILABLE", 
    "getVehClassRestrictions", 
    "getVehClassTags", 
    "inVehClassLimit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION.getVehClassRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION.getVehClassTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION.inVehClassLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, search)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.PREBATTLE_ROSTER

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.PREBATTLE_ROSTER.getRange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.PREBATTLE_ROSTER"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.PrbCooldownManager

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

### gui.prb_control.entities.base.legacy.entity.PrbCooldownManager.getDefaultCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.PrbCooldownManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.PrbCooldownManager.lookupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.PrbCooldownManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.REQUEST_COOLDOWN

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

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.REQUEST_TYPE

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

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.SoftException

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.prb_control.entities.base.legacy.entity._LegacyEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "fini", 
    "request"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity", 
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity._LegacyEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity._LegacyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity._LegacyEntity.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.entity._LegacyEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.legacy.entity.decodeRoster

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (roster)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.legacy.entity.g_eventDispatcher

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.entity.g_playerEvents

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.legacy.entity.makePrebattleSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settings=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.prb_control.entities.base.legacy.entity - **IMPORTS** -> gui.Scaleform.daapi.view.dialogs.rally_dialog_meta (Runtime module namespace reference)
- gui.prb_control.entities.base.legacy.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.PrbFunctionalFlags (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.setExtData (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.configure (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.isVisualOnly (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.setAccountsToInvite (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.canJoin (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.setKeepCurrentView (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.canCreate (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.PrbCooldownManager - **INHERITS** -> gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.PrbCooldownManager - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.PrbCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.PrbCooldownManager - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.PrbCooldownManager.lookupName (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity - **IMPORTS** -> account_helpers (Runtime module namespace reference)
- gui.prb_control.entities.base.legacy.entity.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity._LegacyEntity - **INHERITS** -> gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity._LegacyEntity - **INHERITS** -> gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity._LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity._LegacyEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity._LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity._LegacyEntity.request (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.PREBATTLE_ROSTER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.PREBATTLE_ROSTER - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.PREBATTLE_ROSTER.getRange (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity - **IMPORTS** -> gui.prb_control.items.prb_items (Runtime module namespace reference)
- gui.prb_control.entities.base.legacy.entity.ILegacyIntroListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.ILegacyIntroListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ILegacyIntroListener.onLegacyRosterReceived (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyIntroListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ILegacyIntroListener.onLegacyListReceived (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ListenersCollection - **INHERITS** -> gui.shared.utils.listeners_collection.IListenersCollection (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.ListenersCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ListenersCollection.addListener (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ListenersCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ListenersCollection.suspend (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ListenersCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ListenersCollection.addMutualListeners (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ListenersCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ListenersCollection.resume (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ListenersCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ListenersCollection.getListenersIterator (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ListenersCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ListenersCollection.clear (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ListenersCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ListenersCollection.hasListener (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ListenersCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ListenersCollection._invokeListeners (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ListenersCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ListenersCollection._setListenerClass (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ListenersCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ListenersCollection.removeListener (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroPermissions - **INHERITS** -> gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyIntroPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **INHERITS** -> gui.prb_control.entities.base.legacy.entity._LegacyEntity (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.swapTeams (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity._setPlayerNotReady (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onPropertyUpdated (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.kickPlayer (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onPlayerAdded (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity._setTeamReady (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity._getRoleByDatabaseID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onSettingUpdated (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.getLimits (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.getTeamState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onPlayerRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.init (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity._processValidationResult (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.setTeamState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onRosterReceived (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.getBonusType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.getPlayerInfoByDbID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity._setPlayerReady (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.setPlayerState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.getPlayerInfo (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.isPlayerJoined (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.resetPlayerState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.setLimits (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity._getPlayersStateStats (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.getRoles (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.getSettings (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onPlayerStateChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.getID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.getPlayerTeam (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.sendInvites (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.getProps (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.isCommander (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.getRosterKey (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onTeamStatesReceived (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity._setTeamNotReady (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity.assign (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntity (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getRosterKey (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getRoles (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getSettings (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity._getRoleByDatabaseID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getPlayerTeam (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getLimits (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.hasGUIPage (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getPlayersStateStats (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getTeamState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.isGUIProcessed (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.init (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getCtrlType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getPlayerInfo (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getPlayerInfoByDbID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity._goToHangar (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getRosters (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyPermissions - **INHERITS** -> gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canSetTeamState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canChangeGamePlayMask (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canChangeComment (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canChangeArena (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canChangeArenaVOIP (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canMakeOpenedClosed (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canChangePlayerTeam (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canAssignToTeam (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity - **INHERITS** -> gui.prb_control.entities.base.legacy.entity._LegacyEntity (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity._onListReceived (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity.init (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **INHERITS** -> gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **INHERITS** -> gui.prb_control.entities.base.entity.PrbFunctionalFlags (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.invalidate (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.restore (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.isInCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.resetCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity._BasePrbEntity__showDefaultDialog (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.init (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getCtrlType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.showDialog (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity._createCooldownManager (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity._goToHangar (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.resetPlayerState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.isPlayerJoined (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.rejoin (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.canSwitch (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.canInvite (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.isActive (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.setCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.isInQueue (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getIntroType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.canDoActionWithoutVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.request (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.doAction (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.showGUI (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.isCommander (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getRequestCtx (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity._createScheduler (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.BasePrbEntity.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.entities.base.legacy.entity.PREBATTLE_INIT_STEP - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.LegacyLimits - **INHERITS** -> gui.prb_control.entities.base.limits.LimitsCollection (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION.getVehClassTags (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION.getVehClassRestrictions (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION.inVehClassLimit (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity - **IMPORTS** -> gui.prb_control.formatters.messages (Runtime module namespace reference)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions - **INHERITS** -> gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.isCreator (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canSetTeamState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangeSetting (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangeGamePlayMask (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangeComment (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangeDivision (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangeArena (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangeArenaVOIP (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canMakeOpenedClosed (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangePlayerTeam (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canAssignToTeam (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canStartBattle (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.CTRL_ENTITY_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.REQUEST_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.prb_control.entities.base.legacy.entity - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.prb_control.entities.base.legacy.entity.LegacyInitEntity - **INHERITS** -> gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.LegacyInitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyInitEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyInitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyInitEntity._LegacyInitEntity__isPrebattleInited (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyInitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyInitEntity.prb_onRosterReceived (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyInitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyInitEntity.prb_onSettingsReceived (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyInitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.LegacyInitEntity.init (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.ILegacyListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ILegacyListener.onPropertyUpdated (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ILegacyListener.onPlayerTeamNumberChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ILegacyListener.onRostersChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ILegacyListener.onPlayerStateChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ILegacyListener.onSettingUpdated (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ILegacyListener.onTeamStatesReceived (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ILegacyListener.onPlayerAdded (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ILegacyListener.onPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.ILegacyListener.onPlayerRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.prb_control.entities.base.legacy.entity.JoinLegacyModeCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.JoinLegacyModeCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.JoinLegacyModeCtx.getBonusType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.JoinLegacyModeCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.entity.JoinLegacyModeCtx.getID (Runtime class dictionary)