# frontline.gui.prb_control

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frontline.gui.prb_control
- **Objects:** 27
- **Updated:** 2026-12-02 10:59:15

## Objects

### frontline.gui.prb_control

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/prb_control/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "FrontLineStorage", 
    "FrontlineBattleResultStatsCtrl", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "absolute_import", 
    "entities", 
    "extendIntroByType", 
    "extendSupportedIntroByType", 
    "fl_entity", 
    "fl_squad_entity", 
    "fl_training_entity", 
    "makeQueueName", 
    "registerBattleResultStatsCtrl", 
    "registerEntryPoint", 
    "registerFLPrebattles", 
    "registerLegacyEntity", 
    "registerLegacyEntryPoint", 
    "registerLegacyEntryPointByType", 
    "registerPrbStorage", 
    "registerQueueEntity", 
    "registerUnitEntity", 
    "registerUnitEntryPointByType", 
    "storages"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.prb_control.ARENA_BONUS_TYPE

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

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.prb_control.FrontLineStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_GUI_TYPE"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.SessionStorage"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.prb_control.FrontlineBattleResultStatsCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear", 
    "ctrlImplType", 
    "getResults", 
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.prb_control.FrontlineBattleResultStatsCtrl.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.FrontlineBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.prb_control.FrontlineBattleResultStatsCtrl.ctrlImplType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.FrontlineBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.prb_control.FrontlineBattleResultStatsCtrl.getResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.FrontlineBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.prb_control.FrontlineBattleResultStatsCtrl.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.FrontlineBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.prb_control.FrontlineBattleResultStatsCtrl.onResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.FrontlineBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.prb_control.FrontlineBattleResultStatsCtrl.onShowResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.FrontlineBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.prb_control.FrontlineBattleResultStatsCtrl.setResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.FrontlineBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.prb_control.PREBATTLE_ACTION_NAME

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

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.prb_control.PREBATTLE_TYPE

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

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.prb_control.QUEUE_TYPE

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.extendIntroByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline.gui.prb_control.extendSupportedIntroByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (items)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline.gui.prb_control.makeQueueName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.registerBattleResultStatsCtrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType, itemCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.prb_control.registerEntryPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actionName, entryPointCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline.gui.prb_control.registerFLPrebattles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.prb_control.registerLegacyEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pbrType, entityCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### frontline.gui.prb_control.registerLegacyEntryPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actionName, entryPointCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline.gui.prb_control.registerLegacyEntryPointByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pbrType, entryPointCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline.gui.prb_control.registerPrbStorage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, storage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline.gui.prb_control.registerQueueEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, queueCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.registerUnitEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pbrType, entityCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### frontline.gui.prb_control.registerUnitEntryPointByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pbrType, entryPointCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- frontline.gui.prb_control.FrontLineStorage - **INHERITS** -> gui.prb_control.storages.local_storage.SessionStorage (Runtime class __bases__)
- frontline.gui.prb_control - **IMPORTS** -> frontline.gui.prb_control.entities.epic.pre_queue.entity (Runtime module namespace reference)
- frontline.gui.prb_control.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control - **IMPORTS** -> frontline.gui.prb_control.entities.epic_battle_training.entity (Runtime module namespace reference)
- frontline.gui.prb_control - **IMPORTS** -> frontline.gui.prb_control.entities (Runtime module namespace reference)
- frontline.gui.prb_control - **IMPORTS** -> frontline.gui.prb_control.entities.epic.squad.entity (Runtime module namespace reference)
- frontline.gui.prb_control - **IMPORTS** -> frontline.gui.prb_control.storages (Runtime module namespace reference)
- frontline.gui.prb_control.FrontlineBattleResultStatsCtrl - **INHERITS** -> gui.battle_results.stats_ctrl.IBattleResultStatsCtrl (Runtime class __bases__)
- frontline.gui.prb_control.FrontlineBattleResultStatsCtrl - **DECLARES_METHOD** -> frontline.gui.prb_control.FrontlineBattleResultStatsCtrl.setResults (Runtime class dictionary)
- frontline.gui.prb_control.FrontlineBattleResultStatsCtrl - **DECLARES_METHOD** -> frontline.gui.prb_control.FrontlineBattleResultStatsCtrl.getVO (Runtime class dictionary)
- frontline.gui.prb_control.FrontlineBattleResultStatsCtrl - **DECLARES_METHOD** -> frontline.gui.prb_control.FrontlineBattleResultStatsCtrl.onShowResults (Runtime class dictionary)
- frontline.gui.prb_control.FrontlineBattleResultStatsCtrl - **DECLARES_METHOD** -> frontline.gui.prb_control.FrontlineBattleResultStatsCtrl.onResultsPosted (Runtime class dictionary)
- frontline.gui.prb_control.FrontlineBattleResultStatsCtrl - **DECLARES_METHOD** -> frontline.gui.prb_control.FrontlineBattleResultStatsCtrl.clear (Runtime class dictionary)
- frontline.gui.prb_control.FrontlineBattleResultStatsCtrl - **DECLARES_METHOD** -> frontline.gui.prb_control.FrontlineBattleResultStatsCtrl.getResults (Runtime class dictionary)
- frontline.gui.prb_control.FrontlineBattleResultStatsCtrl - **DECLARES_PROPERTY** -> frontline.gui.prb_control.FrontlineBattleResultStatsCtrl.ctrlImplType (Runtime property descriptor)