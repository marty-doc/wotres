# gui.game_control

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control
- **Objects:** 38
- **Updated:** 2026-12-02 11:05:06

## Objects

### gui.game_control

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 94, 
  "attribute_names": [
    "AOGAS", 
    "AwardController", 
    "BoostersController", 
    "BrowserController", 
    "ChinaController", 
    "GameSessionController", 
    "GraphicsOptimizationController", 
    "IChallengesController", 
    "IGR", 
    "NotifyController", 
    "PromoController", 
    "RentalsController", 
    "ServerStats", 
    "SoundEventChecker", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "account_completion", 
    "achievements20_controller", 
    "achievements_controller", 
    "achievements_earning_controller", 
    "anonymizer_controller", 
    "badges_controller", 
    "battle_matters_controller", 
    "battle_pass_controller", 
    "blueprints_convert_sale_controller", 
    "blur_controller", 
    "browser_filters", 
    "challenges_controller", 
    "clan_lock_controller", 
    "clan_notification_controller", 
    "collectGameControllers", 
    "collections_controller", 
    "commendations_controller", 
    "constants", 
    "craftmachine_controller", 
    "crew_controller", 
    "easy_tank_equip_controller", 
    "epic_meta_game_ctrl", 
    "event_battles_controller", 
    "events_notifications", 
    "exchange_rates_with_discounts", 
    "extension_stubs", 
    "fading_controller", 
    "gc_constants", 
    "getGameControllersConfig", 
    "gift_system_controller", 
    "hangar_loading_controller", 
    "hangar_switch_controller", 
    "hero_tank_controller", 
    "ingame_tournament_controller", 
    "links", 
    "links_handlers", 
    "live_ops_web_events_controller", 
    "loadout_controller", 
    "lootbox_system_controller", 
    "manual_controller", 
    "mapbox_controller", 
    "maps_training_controller", 
    "oit_availability_controller", 
    "overlay", 
    "platoon_controller", 
    "quests_controller", 
    "ranked_battles_controller", 
    "reactive_comm", 
    "referral_program_controller", 
    "relogin_controller", 
    "rest_bonus_controller", 
    "restore_contoller", 
    "rts_battles_controller", 
    "screencast_controller", 
    "season_provider", 
    "seasons_controller", 
    "seniority_awards_controller", 
    "skeletons", 
    "special_sound_ctrl", 
    "state_tracker", 
    "telecom_rentals_controller", 
    "trade_in", 
    "veh_comparison_basket", 
    "veh_post_progression_controller", 
    "vehicle_playlists_controller", 
    "w2gt_controller", 
    "wallet", 
    "winback_controller", 
    "wot_plus", 
    "wot_plus_controller", 
    "wotlda"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.GraphicsOptimizationController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_GraphicsOptimizationController__handleGuiVisibility", 
    "_GraphicsOptimizationController__onSettingsChanged", 
    "_GraphicsOptimizationController__settingsCore", 
    "fini", 
    "getConfig", 
    "getEnable", 
    "init", 
    "isOptimizationAvailable", 
    "isOptimizationEnabled", 
    "registerOptimizationArea", 
    "switchOptimizationEnabled", 
    "unregisterOptimizationArea", 
    "updateConfig", 
    "updateOptimizationArea"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGraphicsOptimizationController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Graphics and Rendering

### gui.game_control.GraphicsOptimizationController._GraphicsOptimizationController__handleGuiVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GraphicsOptimizationController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, User Interface, Graphics and Rendering

### gui.game_control.GraphicsOptimizationController._GraphicsOptimizationController__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GraphicsOptimizationController"
}

**Additional Topics:** Entities and Components, User Interface, Graphics and Rendering, Resources and Configuration

### gui.game_control.GraphicsOptimizationController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GraphicsOptimizationController"
}

**Additional Topics:** Entities and Components, User Interface, Graphics and Rendering

### gui.game_control.GraphicsOptimizationController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GraphicsOptimizationController"
}

**Additional Topics:** Entities and Components, User Interface, Graphics and Rendering, Resources and Configuration

### gui.game_control.GraphicsOptimizationController.getEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GraphicsOptimizationController"
}

**Additional Topics:** Entities and Components, User Interface, Graphics and Rendering

### gui.game_control.GraphicsOptimizationController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GraphicsOptimizationController"
}

**Additional Topics:** Entities and Components, User Interface, Graphics and Rendering

### gui.game_control.GraphicsOptimizationController.isOptimizationAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GraphicsOptimizationController"
}

**Additional Topics:** Entities and Components, User Interface, Graphics and Rendering

### gui.game_control.GraphicsOptimizationController.isOptimizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GraphicsOptimizationController"
}

**Additional Topics:** Entities and Components, User Interface, Graphics and Rendering

### gui.game_control.GraphicsOptimizationController.registerOptimizationArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GraphicsOptimizationController"
}

**Additional Topics:** Entities and Components, User Interface, Graphics and Rendering

### gui.game_control.GraphicsOptimizationController.switchOptimizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GraphicsOptimizationController"
}

**Additional Topics:** Entities and Components, User Interface, Graphics and Rendering

### gui.game_control.GraphicsOptimizationController.unregisterOptimizationArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optimizationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GraphicsOptimizationController"
}

**Additional Topics:** Entities and Components, User Interface, Graphics and Rendering

### gui.game_control.GraphicsOptimizationController.updateConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GraphicsOptimizationController"
}

**Additional Topics:** Entities and Components, User Interface, Graphics and Rendering, Resources and Configuration

### gui.game_control.GraphicsOptimizationController.updateOptimizationArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optimizationID, x, y, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.GraphicsOptimizationController"
}

**Additional Topics:** Entities and Components, User Interface, Graphics and Rendering

### gui.game_control.IChallengesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "activateChallenge", 
    "activeChallengeID", 
    "availableChallenges", 
    "challengesAvailableForCompletions", 
    "getChallenge", 
    "getChallengeProgress", 
    "getNearestChallengeFinishTime", 
    "getSoonEndingChallenges", 
    "getSoonEndingChallengesForCompletions", 
    "getSortedChallenges", 
    "getTimeToNearestChallengeEnd", 
    "getTimeToUpdateAvailableChallenges", 
    "isChallengeCompleted", 
    "isEnabled", 
    "isEnoughMoneyForRestart", 
    "iterChallenges", 
    "onActiveChallengeChanged", 
    "onChallengesClientUpdated", 
    "onChallengesSettingsChanged", 
    "restartChallenge", 
    "surrenderChallenge", 
    "systemConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.IChallengesController.activateChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.IChallengesController.activeChallengeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.IChallengesController.availableChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.IChallengesController.challengesAvailableForCompletions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.IChallengesController.getChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.IChallengesController.getChallengeProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.IChallengesController.getNearestChallengeFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenges)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.IChallengesController.getSoonEndingChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.IChallengesController.getSoonEndingChallengesForCompletions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.IChallengesController.getSortedChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.IChallengesController.getTimeToNearestChallengeEnd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.IChallengesController.getTimeToUpdateAvailableChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.IChallengesController.isChallengeCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.IChallengesController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.IChallengesController.isEnoughMoneyForRestart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.IChallengesController.iterChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.IChallengesController.restartChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID, isFree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.IChallengesController.surrenderChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Graphics and Rendering

### gui.game_control.IChallengesController.systemConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface

### gui.game_control.collectGameControllers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (configurator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.getGameControllersConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

## Relationships

- gui.game_control - **IMPORTS** -> gui.game_control.quests_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.winback_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.crew_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.seasons_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.achievements20_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.RentalsController (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.clan_lock_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.anonymizer_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.relogin_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.easy_tank_equip_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.ingame_tournament_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.achievements_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.battle_matters_controller (Runtime module namespace reference)
- gui.game_control.IChallengesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.IChallengesController - **DECLARES_METHOD** -> gui.game_control.IChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- gui.game_control.IChallengesController - **DECLARES_METHOD** -> gui.game_control.IChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- gui.game_control.IChallengesController - **DECLARES_METHOD** -> gui.game_control.IChallengesController.getSortedChallenges (Runtime class dictionary)
- gui.game_control.IChallengesController - **DECLARES_METHOD** -> gui.game_control.IChallengesController.isChallengeCompleted (Runtime class dictionary)
- gui.game_control.IChallengesController - **DECLARES_PROPERTY** -> gui.game_control.IChallengesController.systemConfig (Runtime property descriptor)
- gui.game_control.IChallengesController - **DECLARES_METHOD** -> gui.game_control.IChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- gui.game_control.IChallengesController - **DECLARES_METHOD** -> gui.game_control.IChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- gui.game_control.IChallengesController - **DECLARES_METHOD** -> gui.game_control.IChallengesController.surrenderChallenge (Runtime class dictionary)
- gui.game_control.IChallengesController - **DECLARES_METHOD** -> gui.game_control.IChallengesController.iterChallenges (Runtime class dictionary)
- gui.game_control.IChallengesController - **DECLARES_METHOD** -> gui.game_control.IChallengesController.restartChallenge (Runtime class dictionary)
- gui.game_control.IChallengesController - **DECLARES_METHOD** -> gui.game_control.IChallengesController.getChallengeProgress (Runtime class dictionary)
- gui.game_control.IChallengesController - **DECLARES_METHOD** -> gui.game_control.IChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- gui.game_control.IChallengesController - **DECLARES_METHOD** -> gui.game_control.IChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- gui.game_control.IChallengesController - **DECLARES_PROPERTY** -> gui.game_control.IChallengesController.isEnabled (Runtime property descriptor)
- gui.game_control.IChallengesController - **DECLARES_PROPERTY** -> gui.game_control.IChallengesController.activeChallengeID (Runtime property descriptor)
- gui.game_control.IChallengesController - **DECLARES_METHOD** -> gui.game_control.IChallengesController.availableChallenges (Runtime class dictionary)
- gui.game_control.IChallengesController - **DECLARES_METHOD** -> gui.game_control.IChallengesController.activateChallenge (Runtime class dictionary)
- gui.game_control.IChallengesController - **DECLARES_METHOD** -> gui.game_control.IChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- gui.game_control.IChallengesController - **DECLARES_METHOD** -> gui.game_control.IChallengesController.getChallenge (Runtime class dictionary)
- gui.game_control - **IMPORTS** -> gui.game_control.oit_availability_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.event_battles_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.collections_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.seniority_awards_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.SoundEventChecker (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> skeletons (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.vehicle_playlists_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.battle_pass_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.telecom_rentals_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.wot_plus_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.hero_tank_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.browser_filters (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.PromoController (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.reactive_comm (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.maps_training_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.w2gt_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.special_sound_ctrl (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.lootbox_system_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.links (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.platoon_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.live_ops_web_events_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.loadout_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.rest_bonus_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.craftmachine_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.season_provider (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.exchange_rates_with_discounts (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.links_handlers (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.AwardController (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.ChinaController (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.gc_constants (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.restore_contoller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.epic_meta_game_ctrl (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.NotifyController (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.challenges_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.blur_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.commendations_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.IGR (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.events_notifications (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.state_tracker (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.rts_battles_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.referral_program_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.extension_stubs (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.screencast_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.hangar_switch_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.GameSessionController (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.trade_in (Runtime module namespace reference)
- gui.game_control.GraphicsOptimizationController - **INHERITS** -> skeletons.gui.game_control.IGraphicsOptimizationController (Runtime class __bases__)
- gui.game_control.GraphicsOptimizationController - **DECLARES_METHOD** -> gui.game_control.GraphicsOptimizationController.getEnable (Runtime class dictionary)
- gui.game_control.GraphicsOptimizationController - **DECLARES_METHOD** -> gui.game_control.GraphicsOptimizationController._GraphicsOptimizationController__handleGuiVisibility (Runtime class dictionary)
- gui.game_control.GraphicsOptimizationController - **DECLARES_METHOD** -> gui.game_control.GraphicsOptimizationController.updateOptimizationArea (Runtime class dictionary)
- gui.game_control.GraphicsOptimizationController - **DECLARES_METHOD** -> gui.game_control.GraphicsOptimizationController.isOptimizationAvailable (Runtime class dictionary)
- gui.game_control.GraphicsOptimizationController - **DECLARES_METHOD** -> gui.game_control.GraphicsOptimizationController.fini (Runtime class dictionary)
- gui.game_control.GraphicsOptimizationController - **DECLARES_METHOD** -> gui.game_control.GraphicsOptimizationController._GraphicsOptimizationController__onSettingsChanged (Runtime class dictionary)
- gui.game_control.GraphicsOptimizationController - **DECLARES_METHOD** -> gui.game_control.GraphicsOptimizationController.isOptimizationEnabled (Runtime class dictionary)
- gui.game_control.GraphicsOptimizationController - **DECLARES_METHOD** -> gui.game_control.GraphicsOptimizationController.unregisterOptimizationArea (Runtime class dictionary)
- gui.game_control.GraphicsOptimizationController - **DECLARES_METHOD** -> gui.game_control.GraphicsOptimizationController.updateConfig (Runtime class dictionary)
- gui.game_control.GraphicsOptimizationController - **DECLARES_METHOD** -> gui.game_control.GraphicsOptimizationController.switchOptimizationEnabled (Runtime class dictionary)
- gui.game_control.GraphicsOptimizationController - **DECLARES_METHOD** -> gui.game_control.GraphicsOptimizationController.init (Runtime class dictionary)
- gui.game_control.GraphicsOptimizationController - **DECLARES_METHOD** -> gui.game_control.GraphicsOptimizationController.registerOptimizationArea (Runtime class dictionary)
- gui.game_control.GraphicsOptimizationController - **DECLARES_METHOD** -> gui.game_control.GraphicsOptimizationController.getConfig (Runtime class dictionary)
- gui.game_control - **IMPORTS** -> gui.game_control.veh_comparison_basket (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.wot_plus (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.hangar_loading_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.fading_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.clan_notification_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.BrowserController (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.ServerStats (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.overlay (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.veh_post_progression_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.ranked_battles_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.AOGAS (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.wallet (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.achievements_earning_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.manual_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.blueprints_convert_sale_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.wotlda (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.mapbox_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.badges_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.gift_system_controller (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.account_completion (Runtime module namespace reference)
- gui.game_control - **IMPORTS** -> gui.game_control.BoostersController (Runtime module namespace reference)