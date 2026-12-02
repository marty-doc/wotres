# gui.battle_control.controllers.dog_tags_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.dog_tags_ctrl
- **Objects:** 160
- **Updated:** 2026-12-02 11:04:03

## Objects

### gui.battle_control.controllers.dog_tags_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/dog_tags_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "CGF", 
    "CallbackDelayer", 
    "ComponentViewType", 
    "DogTagsController", 
    "Event", 
    "GAME", 
    "GamefaceMarkerComponent", 
    "IBattleController", 
    "IBattleSessionProvider", 
    "IGameplayLogic", 
    "ILobbyContext", 
    "ISettingsCore", 
    "Math", 
    "PlayerDogTag", 
    "_MARKER_HEIGHT_", 
    "_MARKER_INITIAL_DELAY_", 
    "_MARKER_INTERVAL_", 
    "_MARKER_VISIBLE_DISTANCE_", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "cameras", 
    "dependency", 
    "logging", 
    "weakref"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.ARENA_PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.dog_tags_ctrl.ComponentViewType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BACKGROUND", 
    "ENGRAVING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getTabIdx"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.dog_tags_ctrl.ComponentViewType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ComponentViewType"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.dog_tags_ctrl.ComponentViewType.getTabIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ComponentViewType"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_DogTagsController__addDogTagMarker", 
    "_DogTagsController__canShowMarkers", 
    "_DogTagsController__clearMarkers", 
    "_DogTagsController__onArenaPeriodChange", 
    "_DogTagsController__onVehicleEnterWorld", 
    "_DogTagsController__onVehicleLeaveWorld", 
    "_DogTagsController__processVehicles", 
    "_DogTagsController__removeDogTagMarker", 
    "_extendDogTagInfo", 
    "_initDogTagsInfo", 
    "_onPrebattleStateReached", 
    "_updateArenaVehicleVictimsDogTags", 
    "getControllerID", 
    "guiSessionProvider", 
    "lobbyContext", 
    "setKillerDogTag", 
    "setVictimsDogTags", 
    "settingsCore", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__addDogTagMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__canShowMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__clearMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__onArenaPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__onVehicleEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__onVehicleLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__processVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__removeDogTagMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._extendDogTagInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dogTagsInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._initDogTagsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._onPrebattleStateReached

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._updateArenaVehicleVictimsDogTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, victimsDogTags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController.setKillerDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, killerDogTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController.setVictimsDogTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, victimsDogTags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.GAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 76, 
  "attribute_names": [
    "ANONYMIZER", 
    "BATTLE_LOADING_INFO", 
    "BATTLE_LOADING_RANKED_INFO", 
    "CAROUSEL_TYPE", 
    "CHAT_CONTACTS_LIST_ONLY", 
    "COMMANDER_CAM", 
    "COMP7_MINIMAP_SIZE", 
    "CUSTOMIZATION_DISPLAY_TYPE", 
    "DATE_TIME_MESSAGE_INDEX", 
    "DISABLE_BATTLE_CHAT", 
    "DISPLAY_PLATOON_MEMBERS", 
    "DOUBLE_CAROUSEL_TYPE", 
    "DYNAMIC_CAMERA", 
    "ENABLE_BATTLE_NOTIFIER", 
    "ENABLE_OL_FILTER", 
    "ENABLE_REPAIR_TIMER", 
    "ENABLE_SERVER_AIM", 
    "ENABLE_SPAM_FILTER", 
    "ENABLE_SPEEDOMETER", 
    "EPIC_RANDOM_PLAYERS_PANELS_STATE", 
    "GAMEPLAY_CTF", 
    "GAMEPLAY_MASK", 
    "HANGAR_CAM_PARALLAX_ENABLED", 
    "HANGAR_CAM_PERIOD", 
    "HULLLOCK_ENABLED", 
    "INCREASED_ZOOM", 
    "INVITES_FROM_FRIENDS", 
    "LENS_EFFECT", 
    "LIMITED_UI_ACTIVE", 
    "LOGIN_SERVER_SELECTION", 
    "MINIMAP_ALPHA", 
    "MINIMAP_ALPHA_ENABLED", 
    "MINIMAP_DRAW_RANGE", 
    "MINIMAP_MAX_VIEW_RANGE", 
    "MINIMAP_MIN_SPOTTING_RANGE", 
    "MINIMAP_SIZE", 
    "MINIMAP_VIEW_RANGE", 
    "NEWBIE_BATTLE_HINTS", 
    "NEWBIE_PREBATTLE_HINTS", 
    "PLAYERS_PANELS_SHOW_LEVELS", 
    "PLAYERS_PANELS_SHOW_TYPES", 
    "PLAYERS_PANELS_STATE", 
    "POSTMORTEM_MODE", 
    "PRE_COMMANDER_CAM", 
    "RECEIVE_CLAN_INVITES_NOTIFICATIONS", 
    "RECEIVE_FRIENDSHIP_REQUEST", 
    "RECEIVE_INVITES_IN_BATTLE", 
    "REPLAY_ENABLED", 
    "SCROLL_SMOOTHING", 
    "SHOW_ARTY_HIT_ON_MAP", 
    "SHOW_DAMAGE_ICON", 
    "SHOW_DATE_MESSAGE", 
    "SHOW_DOGTAG_TO_KILLER", 
    "SHOW_KILLERS_DOGTAG", 
    "SHOW_MARKS_ON_GUN", 
    "SHOW_PERSONAL_ANIMATED_DOGTAG", 
    "SHOW_SECTOR_ON_MAP", 
    "SHOW_TIME_MESSAGE", 
    "SHOW_VECTOR_ON_MAP", 
    "SHOW_VEHICLES_COUNTER", 
    "SHOW_VEHICLE_HP_IN_MINIMAP", 
    "SHOW_VEHICLE_HP_IN_PLAYERS_PANEL", 
    "SHOW_VEH_MODELS_ON_MAP", 
    "SHOW_VICTIMS_DOGTAG", 
    "SNIPER_MODE_BY_SHIFT", 
    "SNIPER_MODE_STABILIZATION", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_ZOOM", 
    "STORE_RECEIVER_IN_BATTLE", 
    "SWITCH_SETUPS_IN_LOADING", 
    "TRAINING_MINIMAP_SIZE", 
    "UNIT_FILTER", 
    "VEHICLE_CAROUSEL_STATS", 
    "W2GT_ENABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "viewKey", 
    "viewName", 
    "viewPath", 
    "visibleDistance", 
    "windowID"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Battle Interface and HUD

### gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent.viewKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent.viewName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent.viewPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent.visibleDistance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Battle Interface and HUD

### gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent.windowID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider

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

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.addOneshotObserver

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.addStateEnterBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.addStateExitBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.addStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.goToLoginByDisconnectRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.goToLoginByError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.goToLoginByEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.goToLoginByKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.goToLoginByRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.postStateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.quitFromGame

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.removeStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext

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

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore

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

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "fromDict", 
    "getComponentByType", 
    "getComponentIter", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag.fromDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dtDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag.getComponentByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag.getComponentIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dog_tags_ctrl._MARKER_HEIGHT_

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.dog_tags_ctrl._MARKER_INITIAL_DELAY_

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.dog_tags_ctrl._MARKER_INTERVAL_

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.dog_tags_ctrl._MARKER_VISIBLE_DISTANCE_

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

150.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.dog_tags_ctrl._logger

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

## Relationships

- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.isReady (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.applySetting (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.fini (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.packSettings (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.clear (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.init (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.getSetting (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.storages (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.options (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.applySettings (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag.getComponentByType (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag.fromDict (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag.toDict (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag.getComponentIter (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer.destroy (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.GAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.dog_tags_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.update (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl - **IMPORTS** -> CGF (Runtime module namespace reference)
- gui.battle_control.controllers.dog_tags_ctrl.ComponentViewType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.dog_tags_ctrl.ComponentViewType - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ComponentViewType._member_type_ (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ComponentViewType - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.ComponentViewType.getTabIdx (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.stop (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.tick (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.start (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.addStateObserver (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.controllers.dog_tags_ctrl - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.battle_control.controllers.dog_tags_ctrl - **IMPORTS** -> AvatarInputHandler.cameras (Runtime module namespace reference)
- gui.battle_control.controllers.dog_tags_ctrl - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.battle_control.controllers.dog_tags_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__removeDogTagMarker (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__processVehicles (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.DogTagsController.setKillerDogTag (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__onVehicleEnterWorld (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._extendDogTagInfo (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__addDogTagMarker (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__canShowMarkers (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.DogTagsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__onArenaPeriodChange (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._updateArenaVehicleVictimsDogTags (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._initDogTagsInfo (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__onVehicleLeaveWorld (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._onPrebattleStateReached (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.DogTagsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.DogTagsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.DogTagsController.setVictimsDogTags (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__clearMarkers (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent.windowID (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent.viewName (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent.viewPath (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent.visibleDistance (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent.viewKey (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.dog_tags_ctrl - **IMPORTS** -> Event (Runtime module namespace reference)