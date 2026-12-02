# gui.battle_control.controllers.hit_direction_ctrl.ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.hit_direction_ctrl.ctrl
- **Objects:** 176
- **Updated:** 2026-12-02 11:04:07

## Objects

### gui.battle_control.controllers.hit_direction_ctrl.ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "ArtyHitPredictionPull", 
    "BATTLE_CTRL_ID", 
    "BaseHitComponent", 
    "EVENT_BUS_SCOPE", 
    "GameEvent", 
    "HIT_INDICATOR_MAX_ON_SCREEN", 
    "HitDamageComponent", 
    "HitDamagePull", 
    "HitData", 
    "HitDirectionController", 
    "HitDirectionControllerPlayer", 
    "HitType", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "ISettingsCore", 
    "IViewComponentsController", 
    "SimpleHitData", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "g_eventBus", 
    "logging", 
    "settings_constants", 
    "typing", 
    "viewvalues", 
    "weakref"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ArtyHitPredictionPull__angleDelta", 
    "_ArtyHitPredictionPull__hasHitNear", 
    "_ArtyHitPredictionPull__hitSounds", 
    "_ArtyHitPredictionPull__pollIsFull", 
    "_compareHits", 
    "_createPull", 
    "_hitShown", 
    "clear", 
    "hitNeedPostponed"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull._ArtyHitPredictionPull__hasHitNear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull._ArtyHitPredictionPull__pollIsFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull._compareHits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitData, newHitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull._createPull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull._hitShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull.hitNeedPostponed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "invalidateSettings", 
    "pull", 
    "setUI", 
    "setVisible", 
    "ui"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent.invalidateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent.pull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent.setUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ui, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent.ui

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.EVENT_BUS_SCOPE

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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.GameEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HIT_INDICATOR_MAX_ON_SCREEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamageComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "invalidateSettings"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamageComponent.invalidateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamageComponent"
}

**Additional Topics:** User Interface, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_HitDamagePull__sessionProvider", 
    "_compareHits", 
    "_createPull", 
    "invalidateSettings", 
    "isValidHit", 
    "setIndicator", 
    "settingsCore"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
  ]
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull._compareHits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitData, newHitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull._createPull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull.invalidateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull.isValidHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull.setIndicator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indicatorProxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_HitData__attackReasonID", 
    "_HitData__attackerVehClassTag", 
    "_HitData__attackerVehName", 
    "_HitData__buildFlags", 
    "_HitData__critFlags", 
    "_HitData__critsCount", 
    "_HitData__damage", 
    "_HitData__friendlyFireMode", 
    "_HitData__hitFlags", 
    "_HitData__playerVehMaxHP", 
    "extend", 
    "getAttackerVehicleClassTag", 
    "getAttackerVehicleName", 
    "getCriticalFlags", 
    "getCritsCount", 
    "getDamage", 
    "getHitFlags", 
    "getPlayerVehicleMaxHP", 
    "isAttackerAlly", 
    "isBattleAbilityConsumable", 
    "isBattleConsumables", 
    "isBlocked", 
    "isCritical", 
    "isDamage", 
    "isFriendlyFire", 
    "isHighExplosive", 
    "isNonPlayerAttackReason"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData._HitData__buildFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (attackerID, damage, isAlly, isBlocked, critFlags, isHighExplosive, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.extend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getAttackerVehicleClassTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getAttackerVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getCriticalFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getCritsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getHitFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getPlayerVehicleMaxHP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isAttackerAlly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isBattleAbilityConsumable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isBattleConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isCritical

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isFriendlyFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isHighExplosive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isNonPlayerAttackReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_HitDirectionController__arenaDP", 
    "_HitDirectionController__callbackIDs", 
    "_HitDirectionController__clearHideCallbacks", 
    "_HitDirectionController__controllingVehicleID", 
    "_HitDirectionController__damageIndicatorAllies", 
    "_HitDirectionController__damageIndicatorCrits", 
    "_HitDirectionController__damageIndicatorExtType", 
    "_HitDirectionController__handleGUIVisibility", 
    "_HitDirectionController__isFriendlyFireMode", 
    "_HitDirectionController__isVisible", 
    "_HitDirectionController__onPostmortemKillerVision", 
    "_HitDirectionController__onSettingsChanged", 
    "_HitDirectionController__onVehicleControlling", 
    "_HitDirectionController__uiHitComponents", 
    "_hideAllHits", 
    "addArtyHitPrediction", 
    "addHit", 
    "artyHitIsPostponed", 
    "clearViewComponents", 
    "getControllerID", 
    "getHit", 
    "isVisible", 
    "lobbyContext", 
    "removeArtyHitPrediction", 
    "sessionProvider", 
    "setViewComponents", 
    "setVisible", 
    "settingsCore", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._HitDirectionController__clearHideCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Vehicle Customization, Damage and Destruction

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._HitDirectionController__handleGUIVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Detection and Visibility, Equipment and Consumables

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._HitDirectionController__isFriendlyFireMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._HitDirectionController__onPostmortemKillerVision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, killerVehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._HitDirectionController__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._HitDirectionController__onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._hideAllHits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.addArtyHitPrediction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, yaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.addHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.artyHitIsPostponed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, yaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.getHit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.removeArtyHitPrediction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, yaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionControllerPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
  ]
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionControllerPlayer.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionControllerPlayer"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ARTY_HIT_PREDICTION", 
    "HIT_DAMAGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider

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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clearViewComponents", 
    "getControllerID", 
    "setViewComponents", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SimpleHitData__attackerID", 
    "_SimpleHitData__soundName", 
    "_SimpleHitData__yaw", 
    "extend", 
    "getAttackerID", 
    "getSoundName", 
    "getYaw"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData.extend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData.getAttackerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData.getSoundName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData.getYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.ctrl._logger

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

## Relationships

- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData - **INHERITS** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getHitFlags (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getAttackerVehicleName (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.extend (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getCriticalFlags (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getAttackerVehicleClassTag (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isNonPlayerAttackReason (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getCritsCount (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getDamage (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isCritical (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData._HitData__buildFlags (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isFriendlyFire (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isBattleConsumables (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isAttackerAlly (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isBlocked (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isDamage (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getPlayerVehicleMaxHP (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isBattleAbilityConsumable (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isHighExplosive (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent.pull (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent.clear (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent.setUI (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent.ui (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent.invalidateSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent.setVisible (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull - **INHERITS** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull._hitShown (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull._createPull (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull.clear (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull._compareHits (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull.hitNeedPostponed (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull._ArtyHitPredictionPull__pollIsFull (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull._ArtyHitPredictionPull__hasHitNear (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.GameEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.update (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamageComponent - **INHERITS** -> gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamageComponent - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamageComponent.invalidateSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitType - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitType._member_type_ (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController - **INHERITS** -> gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._hideAllHits (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._HitDirectionController__onSettingsChanged (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.addArtyHitPrediction (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._HitDirectionController__handleGUIVisibility (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._HitDirectionController__onVehicleControlling (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._HitDirectionController__clearHideCallbacks (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.addHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.getHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.removeArtyHitPrediction (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._HitDirectionController__isFriendlyFireMode (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.artyHitIsPostponed (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.isVisible (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.setVisible (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._HitDirectionController__onPostmortemKillerVision (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull - **INHERITS** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull._createPull (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull.setIndicator (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull._compareHits (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull.isValidHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull.invalidateSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.isReady (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.applySetting (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.fini (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.packSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.clear (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.init (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.getSetting (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.storages (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.options (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.applySettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl - **IMPORTS** -> account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData.getAttackerID (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData.getSoundName (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData.extend (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData.getYaw (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionControllerPlayer - **INHERITS** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionControllerPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionControllerPlayer.stopControl (Runtime class dictionary)