# gui.battle_control.controllers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.battle_control.controllers
- **Objects:** 101
- **Updated:** 2026-12-02 11:03:57

## Objects

### gui.battle_control.controllers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 80, 
  "attribute_names": [
    "BattleSessionSetup", 
    "ClassicControllersRepository", 
    "DynamicControllersLocator", 
    "SharedControllersLocator", 
    "SharedControllersRepository", 
    "_ControllersRepository", 
    "absolute_import", 
    "aiming_sounds_ctrl", 
    "anonymizer_fakes_ctrl", 
    "appearance_cache_ctrls", 
    "area_marker_ctrl", 
    "arena_border_ctrl", 
    "arena_load_ctrl", 
    "auto_shoot_guns", 
    "avatar_stats_ctrl", 
    "battle_field_ctrl", 
    "battle_hints", 
    "battle_notifier_ctrl", 
    "callout_ctrl", 
    "chat_cmd_ctrl", 
    "collectBattleControllerRepo", 
    "collectDynamicBattleControllerRepo", 
    "collectSharedControllerRepo", 
    "commendations_messages_ctrl", 
    "consumables", 
    "createDynamic", 
    "createShared", 
    "crosshair_proxy", 
    "deathzones_ctrl", 
    "debug_ctrl", 
    "default_maps_ctrl", 
    "dog_tags_ctrl", 
    "drr_scale_ctrl", 
    "dyn_squad_functional", 
    "epic_maps_ctrl", 
    "epic_missions_ctrl", 
    "epic_team_bases_ctrl", 
    "feedback_adaptor", 
    "feedback_events", 
    "game_messages_ctrl", 
    "game_notification_ctrl", 
    "game_restrictions_msgs_ctrl", 
    "hit_direction_ctrl", 
    "ingame_help_ctrl", 
    "interfaces", 
    "kill_cam_ctrl", 
    "map_zones_ctrl", 
    "msgs_ctrl", 
    "period_ctrl", 
    "perk_ctrl", 
    "personal_death_zones_gui_ctrl", 
    "personal_efficiency_ctrl", 
    "points_of_interest_ctrl", 
    "prebattle_highlights", 
    "prebattle_setup_ctrl", 
    "prebattle_setups_ctrl", 
    "prefab_effects_availability_ctrl", 
    "progress_circle_ctrl", 
    "quest_progress", 
    "repositories", 
    "sound_ctrls", 
    "spam_protection", 
    "spectator_ctrl", 
    "spotting_indicators_ctrl", 
    "team_bases_ctrl", 
    "team_health_bar_ctrl", 
    "vehicle_passenger", 
    "vehicle_state_ctrl", 
    "vehicles_tracking", 
    "view_points_ctrl", 
    "vse_hud_settings_ctrl", 
    "w2gt"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.BattleSessionSetup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "arenaDP", 
    "arenaEntity", 
    "arenaVisitor", 
    "avatar", 
    "battleCtx", 
    "clear", 
    "gasAttackMgr", 
    "isReplayPlaying", 
    "isReplayRecording", 
    "registerArenaCtrl", 
    "registerViewComponentsCtrl", 
    "replayCtrl", 
    "sessionProvider"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.BattleSessionSetup.arenaDP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.BattleSessionSetup"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.BattleSessionSetup.arenaEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.BattleSessionSetup"
}

**Additional Topics:** Battle Logic, Entities and Components, BigWorld Engine, User Interface

### gui.battle_control.controllers.BattleSessionSetup.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.BattleSessionSetup"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.BattleSessionSetup.battleCtx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.BattleSessionSetup"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.BattleSessionSetup.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.BattleSessionSetup"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.BattleSessionSetup.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.BattleSessionSetup"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.BattleSessionSetup.isReplayRecording

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.BattleSessionSetup"
}

**Additional Topics:** Replays and Battle Recording, Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.BattleSessionSetup.registerArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.BattleSessionSetup"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.BattleSessionSetup.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.BattleSessionSetup"
}

**Additional Topics:** User Interface, Entities and Components

### gui.battle_control.controllers.ClassicControllersRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getAppearanceCacheController", 
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.ClassicControllersRepository._getAppearanceCacheController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.ClassicControllersRepository"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### gui.battle_control.controllers.ClassicControllersRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.ClassicControllersRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.DynamicControllersLocator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "appearanceCache", 
    "battleField", 
    "battleHints", 
    "battleNotifier", 
    "commendationsMessagesController", 
    "deathScreen", 
    "debug", 
    "dogTags", 
    "dynSquads", 
    "gameNotifications", 
    "getControllerByID", 
    "maps", 
    "missions", 
    "overrideSettingsController", 
    "perks", 
    "playerGameModeData", 
    "pointsOfInterest", 
    "prebattleHighlightsController", 
    "prebattleSetup", 
    "progressTimer", 
    "progression", 
    "radar", 
    "repair", 
    "respawn", 
    "shotsResultSound", 
    "soundPlayers", 
    "spawn", 
    "teamBases", 
    "teamHealthBar", 
    "vehicleCount", 
    "vseHUDSettings", 
    "w2GTBattleController"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories._ControllersLocator", 
    "skeletons.gui.battle_session.IDynamicControllersLocator"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.DynamicControllersLocator.appearanceCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### gui.battle_control.controllers.DynamicControllersLocator.battleField

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.DynamicControllersLocator.battleHints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.DynamicControllersLocator.battleNotifier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.DynamicControllersLocator.commendationsMessagesController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.DynamicControllersLocator.deathScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### gui.battle_control.controllers.DynamicControllersLocator.debug

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.DynamicControllersLocator.dogTags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.DynamicControllersLocator.dynSquads

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.DynamicControllersLocator.gameNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Social Features and Communication

### gui.battle_control.controllers.DynamicControllersLocator.getControllerByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.DynamicControllersLocator.maps

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.DynamicControllersLocator.missions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.battle_control.controllers.DynamicControllersLocator.overrideSettingsController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Resources and Configuration

### gui.battle_control.controllers.DynamicControllersLocator.perks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.battle_control.controllers.DynamicControllersLocator.playerGameModeData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.DynamicControllersLocator.pointsOfInterest

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.DynamicControllersLocator.prebattleHighlightsController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.DynamicControllersLocator.prebattleSetup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.DynamicControllersLocator.progressTimer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Timers and Scheduling

### gui.battle_control.controllers.DynamicControllersLocator.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.battle_control.controllers.DynamicControllersLocator.radar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.DynamicControllersLocator.repair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.DynamicControllersLocator.respawn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.DynamicControllersLocator.shotsResultSound

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.DynamicControllersLocator.soundPlayers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.DynamicControllersLocator.spawn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.DynamicControllersLocator.teamBases

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.DynamicControllersLocator.teamHealthBar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### gui.battle_control.controllers.DynamicControllersLocator.vehicleCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.battle_control.controllers.DynamicControllersLocator.vseHUDSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Resources and Configuration

### gui.battle_control.controllers.DynamicControllersLocator.w2GTBattleController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.SharedControllersLocator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "aimingSounds", 
    "ammo", 
    "anonymizerFakesCtrl", 
    "areaMarker", 
    "arenaBorder", 
    "arenaLoad", 
    "arenaPeriod", 
    "armorFlashlight", 
    "autoShootCtrl", 
    "battleSpamCtrl", 
    "calloutCtrl", 
    "chatCommands", 
    "crosshair", 
    "deathzones", 
    "drrScale", 
    "equipments", 
    "feedback", 
    "hitDirection", 
    "ingameHelp", 
    "killCamCtrl", 
    "mapZones", 
    "messages", 
    "optionalDevices", 
    "personalEfficiencyCtrl", 
    "prebattleSetups", 
    "privateStats", 
    "questProgress", 
    "spectator", 
    "spottingIndicatorsCtrl", 
    "vehiclePassenger", 
    "vehicleState", 
    "vehiclesTracking", 
    "viewPoints"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories._ControllersLocator", 
    "skeletons.gui.battle_session.ISharedControllersLocator"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.SharedControllersLocator.aimingSounds

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Entities and Components

### gui.battle_control.controllers.SharedControllersLocator.ammo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.SharedControllersLocator.anonymizerFakesCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.SharedControllersLocator.areaMarker

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.SharedControllersLocator.arenaBorder

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.SharedControllersLocator.arenaLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.SharedControllersLocator.arenaPeriod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.SharedControllersLocator.armorFlashlight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** User Interface, Armor and Protection, Battle Logic, Entities and Components

### gui.battle_control.controllers.SharedControllersLocator.autoShootCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.SharedControllersLocator.battleSpamCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.SharedControllersLocator.calloutCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.battle_control.controllers.SharedControllersLocator.chatCommands

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Social Features and Communication

### gui.battle_control.controllers.SharedControllersLocator.crosshair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.SharedControllersLocator.deathzones

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### gui.battle_control.controllers.SharedControllersLocator.drrScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.SharedControllersLocator.equipments

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.SharedControllersLocator.feedback

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.SharedControllersLocator.hitDirection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### gui.battle_control.controllers.SharedControllersLocator.ingameHelp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.SharedControllersLocator.killCamCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.SharedControllersLocator.mapZones

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### gui.battle_control.controllers.SharedControllersLocator.messages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.SharedControllersLocator.optionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.personalEfficiencyCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.SharedControllersLocator.prebattleSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.SharedControllersLocator.privateStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.SharedControllersLocator.questProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.battle_control.controllers.SharedControllersLocator.spectator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.SharedControllersLocator.spottingIndicatorsCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Entities and Components, User Interface

### gui.battle_control.controllers.SharedControllersLocator.vehiclePassenger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.battle_control.controllers.SharedControllersLocator.vehicleState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.battle_control.controllers.SharedControllersLocator.vehiclesTracking

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.battle_control.controllers.SharedControllersLocator.viewPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### gui.battle_control.controllers.SharedControllersRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "create", 
    "getAreaMarkersController", 
    "getArenaBorderController", 
    "getChatCommandsController", 
    "getMessagesController", 
    "getOptionalDevicesController"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories._ControllersRepository"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.SharedControllersRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.SharedControllersRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.SharedControllersRepository.getAreaMarkersController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.SharedControllersRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.SharedControllersRepository.getArenaBorderController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.SharedControllersRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.SharedControllersRepository.getChatCommandsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup, feedback, ammo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.SharedControllersRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Social Features and Communication

### gui.battle_control.controllers.SharedControllersRepository.getMessagesController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.SharedControllersRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.SharedControllersRepository.getOptionalDevicesController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.SharedControllersRepository"
}

### gui.battle_control.controllers._ControllersRepository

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers._ControllersRepository.addArenaController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers._ControllersRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers._ControllersRepository.addArenaViewController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers._ControllersRepository"
}

**Additional Topics:** Battle Logic, User Interface, Entities and Components

### gui.battle_control.controllers._ControllersRepository.addController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers._ControllersRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers._ControllersRepository.addViewController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers._ControllersRepository"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### gui.battle_control.controllers._ControllersRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers._ControllersRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers._ControllersRepository.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers._ControllersRepository"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### gui.battle_control.controllers._ControllersRepository.getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers._ControllersRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.collectBattleControllerRepo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, setup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.collectDynamicBattleControllerRepo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (setup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.collectSharedControllerRepo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, setup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.createDynamic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (setup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.createShared

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (setup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

## Relationships

- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.battle_field_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.spectator_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.DynamicControllersLocator - **INHERITS** -> gui.battle_control.controllers.repositories._ControllersLocator (Runtime class __bases__)
- gui.battle_control.controllers.DynamicControllersLocator - **INHERITS** -> skeletons.gui.battle_session.IDynamicControllersLocator (Runtime class __bases__)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.spawn (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.repair (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.soundPlayers (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.dynSquads (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.appearanceCache (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.radar (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.gameNotifications (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.pointsOfInterest (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.overrideSettingsController (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.playerGameModeData (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.w2GTBattleController (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.maps (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.dogTags (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.battleNotifier (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.battleHints (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.vseHUDSettings (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.shotsResultSound (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.commendationsMessagesController (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_METHOD** -> gui.battle_control.controllers.DynamicControllersLocator.getControllerByID (Runtime class dictionary)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.vehicleCount (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.prebattleSetup (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.teamBases (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.battleField (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.missions (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.progression (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.deathScreen (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.respawn (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.prebattleHighlightsController (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.perks (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.progressTimer (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.debug (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.DynamicControllersLocator.teamHealthBar (Runtime property descriptor)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.quest_progress (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.repositories (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.period_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.arena_border_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.team_health_bar_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.map_zones_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.area_marker_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.hit_direction_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.feedback_adaptor (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.perk_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.callout_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.kill_cam_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.points_of_interest_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.SharedControllersRepository - **INHERITS** -> gui.battle_control.controllers.repositories._ControllersRepository (Runtime class __bases__)
- gui.battle_control.controllers.SharedControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.SharedControllersRepository.getOptionalDevicesController (Runtime class dictionary)
- gui.battle_control.controllers.SharedControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.SharedControllersRepository.getChatCommandsController (Runtime class dictionary)
- gui.battle_control.controllers.SharedControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.SharedControllersRepository.create (Runtime class dictionary)
- gui.battle_control.controllers.SharedControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.SharedControllersRepository.getArenaBorderController (Runtime class dictionary)
- gui.battle_control.controllers.SharedControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.SharedControllersRepository.getAreaMarkersController (Runtime class dictionary)
- gui.battle_control.controllers.SharedControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.SharedControllersRepository.getMessagesController (Runtime class dictionary)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.crosshair_proxy (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.prebattle_highlights (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.vehicle_state_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.battle_notifier_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.deathzones_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.prefab_effects_availability_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.SharedControllersLocator - **INHERITS** -> gui.battle_control.controllers.repositories._ControllersLocator (Runtime class __bases__)
- gui.battle_control.controllers.SharedControllersLocator - **INHERITS** -> skeletons.gui.battle_session.ISharedControllersLocator (Runtime class __bases__)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.prebattleSetups (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.arenaPeriod (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.armorFlashlight (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.feedback (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.vehicleState (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.vehiclesTracking (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.mapZones (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.calloutCtrl (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.arenaBorder (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.aimingSounds (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.questProgress (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.personalEfficiencyCtrl (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.privateStats (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.arenaLoad (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.deathzones (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.viewPoints (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.drrScale (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.battleSpamCtrl (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.hitDirection (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.equipments (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.spottingIndicatorsCtrl (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.chatCommands (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.optionalDevices (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.killCamCtrl (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.autoShootCtrl (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.vehiclePassenger (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.messages (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.areaMarker (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.ingameHelp (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.crosshair (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.spectator (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.anonymizerFakesCtrl (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.SharedControllersLocator.ammo (Runtime property descriptor)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.battle_hints (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.team_bases_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.personal_death_zones_gui_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.debug_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.game_restrictions_msgs_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.epic_team_bases_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.anonymizer_fakes_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.ClassicControllersRepository - **INHERITS** -> gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses (Runtime class __bases__)
- gui.battle_control.controllers.ClassicControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.ClassicControllersRepository._getAppearanceCacheController (Runtime class dictionary)
- gui.battle_control.controllers.ClassicControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.ClassicControllersRepository.create (Runtime class dictionary)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.spam_protection (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.view_points_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.epic_maps_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.vse_hud_settings_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.vehicles_tracking (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.progress_circle_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.sound_ctrls (Runtime module namespace reference)
- gui.battle_control.controllers.BattleSessionSetup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.BattleSessionSetup - **DECLARES_PROPERTY** -> gui.battle_control.controllers.BattleSessionSetup.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.BattleSessionSetup - **DECLARES_PROPERTY** -> gui.battle_control.controllers.BattleSessionSetup.arenaEntity (Runtime property descriptor)
- gui.battle_control.controllers.BattleSessionSetup - **DECLARES_PROPERTY** -> gui.battle_control.controllers.BattleSessionSetup.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.BattleSessionSetup - **DECLARES_METHOD** -> gui.battle_control.controllers.BattleSessionSetup.clear (Runtime class dictionary)
- gui.battle_control.controllers.BattleSessionSetup - **DECLARES_PROPERTY** -> gui.battle_control.controllers.BattleSessionSetup.battleCtx (Runtime property descriptor)
- gui.battle_control.controllers.BattleSessionSetup - **DECLARES_PROPERTY** -> gui.battle_control.controllers.BattleSessionSetup.arenaDP (Runtime property descriptor)
- gui.battle_control.controllers.BattleSessionSetup - **DECLARES_PROPERTY** -> gui.battle_control.controllers.BattleSessionSetup.isReplayRecording (Runtime property descriptor)
- gui.battle_control.controllers.BattleSessionSetup - **DECLARES_METHOD** -> gui.battle_control.controllers.BattleSessionSetup.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.BattleSessionSetup - **DECLARES_METHOD** -> gui.battle_control.controllers.BattleSessionSetup.registerArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.consumables (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.chat_cmd_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.commendations_messages_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.drr_scale_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.appearance_cache_ctrls (Runtime module namespace reference)
- gui.battle_control.controllers._ControllersRepository - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleControllersRepository (Runtime class __bases__)
- gui.battle_control.controllers._ControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers._ControllersRepository.addArenaViewController (Runtime class dictionary)
- gui.battle_control.controllers._ControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers._ControllersRepository.addArenaController (Runtime class dictionary)
- gui.battle_control.controllers._ControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers._ControllersRepository.create (Runtime class dictionary)
- gui.battle_control.controllers._ControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers._ControllersRepository.addViewController (Runtime class dictionary)
- gui.battle_control.controllers._ControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers._ControllersRepository.destroy (Runtime class dictionary)
- gui.battle_control.controllers._ControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers._ControllersRepository.addController (Runtime class dictionary)
- gui.battle_control.controllers._ControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers._ControllersRepository.getController (Runtime class dictionary)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.epic_missions_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.w2gt (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.spotting_indicators_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.interfaces (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.auto_shoot_guns (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.avatar_stats_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.ingame_help_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.prebattle_setups_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.aiming_sounds_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.msgs_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.personal_efficiency_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.arena_load_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.feedback_events (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.dyn_squad_functional (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.dog_tags_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.game_messages_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.prebattle_setup_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.vehicle_passenger (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.default_maps_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers - **IMPORTS** -> gui.battle_control.controllers.game_notification_ctrl (Runtime module namespace reference)