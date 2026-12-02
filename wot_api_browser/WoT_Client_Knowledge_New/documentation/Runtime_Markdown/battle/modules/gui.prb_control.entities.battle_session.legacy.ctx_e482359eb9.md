# gui.prb_control.entities.battle_session.legacy.ctx

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.prb_control.entities.battle_session.legacy.ctx
- **Objects:** 27
- **Updated:** 2026-12-02 11:15:18

## Objects

### gui.prb_control.entities.battle_session.legacy.ctx

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/battle_session/legacy/ctx.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BattleSessionSetPlayerStateCtx", 
    "FUNCTIONAL_FLAG", 
    "JoinBattleSessionCtx", 
    "JoinLegacyCtx", 
    "OBSERVER_VEH_INVENTORY_ID", 
    "OBSERVER_VEH_NAME", 
    "ReprInjector", 
    "SetPlayerStateCtx", 
    "g_currentVehicle", 
    "getPrebattleSettings"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.ctx.ARENA_BONUS_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.ctx.BattleSessionSetPlayerStateCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getVehicleInventoryID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.ctx.BattleSessionSetPlayerStateCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.ctx.BattleSessionSetPlayerStateCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.battle_session.legacy.ctx.FUNCTIONAL_FLAG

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.ctx.JoinBattleSessionCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.ctx.JoinLegacyCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_JoinLegacyCtx__prbClusterId", 
    "_JoinLegacyCtx__prbID", 
    "getBonusType", 
    "getID", 
    "getPrbClusterId", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.ctx.JoinLegacyCtx.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.ctx.JoinLegacyCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.ctx.JoinLegacyCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.ctx.JoinLegacyCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.ctx.JoinLegacyCtx.getPrbClusterId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.ctx.JoinLegacyCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.ctx.JoinLegacyCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.ctx.JoinLegacyCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.battle_session.legacy.ctx.OBSERVER_VEH_INVENTORY_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-5000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.battle_session.legacy.ctx.OBSERVER_VEH_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ussr:Observer

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.battle_session.legacy.ctx.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.ctx.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.ctx.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.ctx.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.ctx.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx.doVehicleValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation, Vehicles

### gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx.getLastErrorString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx.isInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx.isReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx.onResponseReceived

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx.setErrorString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.ctx.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.battle_session.legacy.ctx.getPrebattleSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prebattle=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.prb_control.entities.battle_session.legacy.ctx.BattleSessionSetPlayerStateCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.ctx.BattleSessionSetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.ctx.BattleSessionSetPlayerStateCtx.getVehicleInventoryID (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.ctx.JoinBattleSessionCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx.onResponseReceived (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx.setErrorString (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx.isReadyState (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx.getLastErrorString (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx.doVehicleValidation (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx.getVehicleInventoryID (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.ctx.SetPlayerStateCtx.isInitial (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.ctx.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.ctx.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.ctx.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.ctx.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.ctx.ReprInjector.withParent (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.ctx.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.ctx.JoinLegacyCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.ctx.JoinLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.ctx.JoinLegacyCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.ctx.JoinLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.ctx.JoinLegacyCtx.getBonusType (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.ctx.JoinLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.ctx.JoinLegacyCtx.getPrbClusterId (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.ctx.JoinLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.ctx.JoinLegacyCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.ctx - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)