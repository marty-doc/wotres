# battle_royale.gui.battle_control.controllers.repository

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.battle_control.controllers.repository
- **Objects:** 55
- **Updated:** 2026-12-02 10:57:36

## Objects

### battle_royale.gui.battle_control.controllers.repository

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/repository.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "BRVOIPController", 
    "BattleRoyaleAppearanceCacheController", 
    "BattleRoyaleControllersRepository", 
    "NotificationManager", 
    "ShotsResultSoundController", 
    "_ControllersRepository", 
    "absolute_import", 
    "battle_field_ctrl", 
    "battle_hints_ctrl", 
    "death_ctrl", 
    "debug_ctrl", 
    "default_maps_ctrl", 
    "perk_ctrl", 
    "progression_ctrl", 
    "radar_ctrl", 
    "registerBRBattleRepo", 
    "registerBattleControllerRepo", 
    "spawn_ctrl", 
    "vehicles_count_ctrl"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_BRVOIPController__VOIPManager", 
    "_BRVOIPController__handleKeyEvent", 
    "_BRVOIPController__isSoloPlayer", 
    "_BRVOIPController__onChannelAvailable", 
    "_BRVOIPController__restoreChannelState", 
    "_BRVOIPController__sessionProvider", 
    "_BRVOIPController__settingsCore", 
    "_BRVOIPController__subscribe", 
    "_BRVOIPController__tryActivateVOIP", 
    "_BRVOIPController__unsubscribe", 
    "arenaLoadCompleted", 
    "getControllerID", 
    "isJoined", 
    "isTeamVoipEnabled", 
    "isVoipEnabled", 
    "isVoipSupported", 
    "startControl", 
    "stopControl", 
    "toggleChannelConnection"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IBRVOIPController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__VOIPManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__isSoloPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__onChannelAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__restoreChannelState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__tryActivateVOIP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController.isJoined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController.isTeamVoipEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController.isVoipEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController.isVoipSupported

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository.BRVOIPController.toggleChannelConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BRVOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### battle_royale.gui.battle_control.controllers.repository.BattleRoyaleAppearanceCacheController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "EQUIPMENT_VEHICLES", 
    "FORCED_CACHED_VEHICLES", 
    "_precacheExtraResources", 
    "arenaLoadCompleted"
  ], 
  "bases": [
    "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
  ]
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository.BattleRoyaleAppearanceCacheController._precacheExtraResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BattleRoyaleAppearanceCacheController"
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.repository.BattleRoyaleAppearanceCacheController.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BattleRoyaleAppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository.BattleRoyaleControllersRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories._ControllersRepository"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository.BattleRoyaleControllersRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.BattleRoyaleControllersRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository.NotificationManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "RESPAWN_ADDITIONAL_DELAY", 
    "RESPAWN_FAST_SHOW_TIME", 
    "addRespawnMessage", 
    "addRespawnPanel", 
    "addUpgradePanelHandler", 
    "clearQueue", 
    "fini", 
    "handlersList", 
    "onHandlerRealised", 
    "setCurrentHandler", 
    "setUpgradeVisibility", 
    "update", 
    "updateHandlersDependencies"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.repository.NotificationManager.addRespawnMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.NotificationManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.repository.NotificationManager.addRespawnPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, panel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.NotificationManager"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### battle_royale.gui.battle_control.controllers.repository.NotificationManager.addUpgradePanelHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handlerMethod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.NotificationManager"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.repository.NotificationManager.clearQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.NotificationManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.battle_control.controllers.repository.NotificationManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.NotificationManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.repository.NotificationManager.handlersList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.NotificationManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.repository.NotificationManager.onHandlerRealised

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.NotificationManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.repository.NotificationManager.setCurrentHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.NotificationManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.repository.NotificationManager.setUpgradeVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.NotificationManager"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository.NotificationManager.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.NotificationManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.repository.NotificationManager.updateHandlersDependencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.NotificationManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ENEMY_AND_CHASSIS_DAMAGED_BY_PROJECTILE", 
    "ENEMY_AND_GUN_DAMAGED_BY_PROJECTILE", 
    "ENEMY_DAMAGED_BY_DIRECT_EXPLOSION", 
    "ENEMY_DAMAGED_BY_NEAR_EXPLOSION", 
    "ENEMY_DAMAGED_BY_NOT_PIERCING", 
    "ENEMY_DAMAGED_BY_PROJECTILE", 
    "ENEMY_NOT_DAMAGED_AND_NOT_PIERCED", 
    "ENEMY_NOT_DAMAGED_ATTEMPT", 
    "ENEMY_NOT_DAMAGED_ATTEMPT_AND_CHASSIS_DAMAGED", 
    "ENEMY_NOT_DAMAGED_ATTEMPT_AND_GUN_DAMAGED", 
    "ENEMY_NOT_DAMAGED_BY_NEAR_EXPLOSION", 
    "ENEMY_NOT_DAMAGED_NO_ATTEMPT", 
    "ENEMY_NOT_DAMAGED_NO_ATTEMPT_AND_CHASSIS_DAMAGED", 
    "ENEMY_NOT_DAMAGED_NO_ATTEMPT_AND_GUN_DAMAGED", 
    "ENEMY_RICOCHET", 
    "_ARMOR_SCREEN_FLAGS", 
    "_DEFAULT_EVENT_PREFIX", 
    "_FREQUENT_EVENT_PREFIX", 
    "_SHOT_RESULT_SOUND_PRIORITIES", 
    "_ShotsResultSoundController__invalidateCurrentVehicle", 
    "_ShotsResultSoundController__sessionProvider", 
    "getBestShotResultSound", 
    "getBestSoundEventName", 
    "getControllerID", 
    "getVehicleHitResultSound", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "skeletons.gui.sounds.IShotsResultSoundController"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController._ShotsResultSoundController__invalidateCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController.getBestShotResultSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currBest, newSoundName, otherData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController.getBestSoundEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bestSound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController.getVehicleHitResultSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enemyVehID, hitFlags, enemiesHitCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository._ControllersRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ctrls", 
    "addArenaController", 
    "addArenaViewController", 
    "addController", 
    "addViewController", 
    "create", 
    "destroy", 
    "getController"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleControllersRepository"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository._ControllersRepository.addArenaController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository._ControllersRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository._ControllersRepository.addArenaViewController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository._ControllersRepository"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.repository._ControllersRepository.addController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository._ControllersRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository._ControllersRepository.addViewController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository._ControllersRepository"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.repository._ControllersRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository._ControllersRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository._ControllersRepository.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository._ControllersRepository"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository._ControllersRepository.getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.repository._ControllersRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository.registerBRBattleRepo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.repository.registerBattleControllerRepo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, repoCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- battle_royale.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.battle_field_ctrl (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.repository - **IMPORTS** -> battle_royale.gui.battle_control.controllers.radar_ctrl (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.repository.BattleRoyaleControllersRepository - **INHERITS** -> gui.battle_control.controllers.repositories._ControllersRepository (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.repository.BattleRoyaleControllersRepository - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.BattleRoyaleControllersRepository.create (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository - **IMPORTS** -> battle_royale.gui.battle_control.controllers.death_ctrl (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.repository.BattleRoyaleAppearanceCacheController - **INHERITS** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.repository.BattleRoyaleAppearanceCacheController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.BattleRoyaleAppearanceCacheController.arenaLoadCompleted (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BattleRoyaleAppearanceCacheController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.BattleRoyaleAppearanceCacheController._precacheExtraResources (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.perk_ctrl (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.repository - **IMPORTS** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.repository.NotificationManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.repository.NotificationManager - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.NotificationManager.fini (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.NotificationManager - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.NotificationManager.addUpgradePanelHandler (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.NotificationManager - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.NotificationManager.setUpgradeVisibility (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.NotificationManager - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.NotificationManager.addRespawnPanel (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.NotificationManager - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.NotificationManager.update (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.NotificationManager - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.NotificationManager.setCurrentHandler (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.NotificationManager - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.NotificationManager.addRespawnMessage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.NotificationManager - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.NotificationManager.updateHandlersDependencies (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.NotificationManager - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.NotificationManager.clearQueue (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.NotificationManager - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.NotificationManager.onHandlerRealised (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.NotificationManager - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.repository.NotificationManager.handlersList (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController - **INHERITS** -> skeletons.gui.sounds.IShotsResultSoundController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController.stopControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController.getBestShotResultSound (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController.getBestSoundEventName (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController._ShotsResultSoundController__invalidateCurrentVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController.startControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController.getControllerID (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.ShotsResultSoundController.getVehicleHitResultSound (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IBRVOIPController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__handleKeyEvent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__VOIPManager (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__restoreChannelState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.repository.BRVOIPController.isTeamVoipEnabled (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.BRVOIPController.arenaLoadCompleted (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.BRVOIPController.stopControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.repository.BRVOIPController.isJoined (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__tryActivateVOIP (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.repository.BRVOIPController.isVoipSupported (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.repository.BRVOIPController.isVoipEnabled (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__subscribe (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__onChannelAvailable (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.BRVOIPController.startControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.BRVOIPController.getControllerID (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.BRVOIPController.toggleChannelConnection (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__unsubscribe (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository.BRVOIPController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository.BRVOIPController._BRVOIPController__isSoloPlayer (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.debug_ctrl (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.battle_hints.controller (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.repository._ControllersRepository - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleControllersRepository (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.repository._ControllersRepository - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository._ControllersRepository.addArenaViewController (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository._ControllersRepository - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository._ControllersRepository.addArenaController (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository._ControllersRepository - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository._ControllersRepository.create (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository._ControllersRepository - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository._ControllersRepository.addViewController (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository._ControllersRepository - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository._ControllersRepository.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository._ControllersRepository - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository._ControllersRepository.addController (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository._ControllersRepository - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.repository._ControllersRepository.getController (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.repository - **IMPORTS** -> battle_royale.gui.battle_control.controllers.progression_ctrl (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.default_maps_ctrl (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.repository - **IMPORTS** -> battle_royale.gui.battle_control.controllers.spawn_ctrl (Runtime module namespace reference)