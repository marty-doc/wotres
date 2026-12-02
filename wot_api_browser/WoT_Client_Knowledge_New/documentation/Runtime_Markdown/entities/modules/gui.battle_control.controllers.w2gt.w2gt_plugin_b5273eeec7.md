# gui.battle_control.controllers.w2gt.w2gt_plugin

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.w2gt.w2gt_plugin
- **Objects:** 148
- **Updated:** 2026-12-02 11:04:19

## Objects

### gui.battle_control.controllers.w2gt.w2gt_plugin

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BigWorld", 
    "Event", 
    "EventManager", 
    "GAME", 
    "IBattleSessionProvider", 
    "ISettingsCore", 
    "MarkerType", 
    "Math", 
    "STAGE", 
    "SimpleNotifier", 
    "W2GTPlugin", 
    "W2GT_STAGES", 
    "_ARENA_PERIOD_TO_STAGE", 
    "_CALL_INTERVAL", 
    "_PermanentPlugin", 
    "_STAGE_MAP", 
    "_SUB_PLUGINS", 
    "_StageData", 
    "_SubPlugin", 
    "_SubPluginArrival", 
    "_SubPluginOngoing", 
    "_W2GT_BATTLE_ZONE_TYPE", 
    "absolute_import", 
    "avatar_getter", 
    "defaultdict", 
    "dependency", 
    "enum", 
    "isPointInsidePolygonByRayTracing", 
    "namedtuple", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.ARENA_PERIOD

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

### gui.battle_control.controllers.w2gt.w2gt_plugin.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.Event"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.GAME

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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider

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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore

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

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_plugin.MarkerType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BASE_MARKER_TYPE", 
    "HEADQUARTER_MARKER_TYPE", 
    "INVALID_MARKER_TYPE", 
    "LOCATION_MARKER_TYPE", 
    "NON_INTERACTIVE", 
    "TARGET_POINT_MARKER_TYPE", 
    "VEHICLE_MARKER_TYPE", 
    "ZONE_MARKER_TYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getEnumValueByName"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.w2gt.w2gt_plugin.MarkerType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.MarkerType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.w2gt.w2gt_plugin.MarkerType.getEnumValueByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (markerTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.MarkerType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.w2gt.w2gt_plugin.STAGE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ARRIVAL", 
    "FINISHED", 
    "ONGOING", 
    "WAITING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "hasValue"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.STAGE._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.STAGE"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.w2gt.w2gt_plugin.STAGE.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.STAGE"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.SimpleNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.SimpleNotifier"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_W2GTPlugin__addSubPlugin", 
    "_W2GTPlugin__changeSubPlugin", 
    "_W2GTPlugin__destroyWaitedSubPlugins", 
    "_W2GTPlugin__getInitialStage", 
    "_W2GTPlugin__notify", 
    "_W2GTPlugin__onSubPluginStageChanged", 
    "_W2GTPlugin__removeSubPlugin", 
    "_W2GTPlugin__setupStage", 
    "_W2GTPlugin__updateStage", 
    "_W2GTPlugin__updateSubPlugin", 
    "clear", 
    "initialize", 
    "setDestroyed", 
    "updatePeriod"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__addSubPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPluginCls, period, stageData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__changeSubPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, stageData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__destroyWaitedSubPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__getInitialStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__notify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__onSubPluginStageChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__removeSubPlugin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__setupStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__updateStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stageData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__updateSubPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, stageData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataMgr, period, periodStartTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin.setDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin.updatePeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GT_STAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "STAGE1", 
    "STAGE2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._CALL_INTERVAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_PermanentPlugin__finishGui", 
    "_PermanentPlugin__getComponent", 
    "_PermanentPlugin__initializeGui", 
    "_PermanentPlugin__onEnableChanged", 
    "_PermanentPlugin__onRandomEventStarted", 
    "_PermanentPlugin__onSettingsChanged", 
    "_PermanentPlugin__sessionProvider", 
    "_PermanentPlugin__settingsCore", 
    "_PermanentPlugin__updateZones", 
    "_isEnabled", 
    "clear", 
    "initialize", 
    "updateStage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__finishGui

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__getComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarkerID, bcMarkerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__initializeGui

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__onEnableChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__onRandomEventStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__updateZones

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataMgr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin.updateStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._StageData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getCtx", 
    "getNextStageStartTime", 
    "passedTime"
  ], 
  "bases": [
    "gui.battle_control.controllers.w2gt.w2gt_plugin._StageData"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._StageData.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._StageData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._StageData.getNextStageStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stageTimeLimit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._StageData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._StageData.passedTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._StageData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_NEXT_STAGE", 
    "_STAGE", 
    "_SubPlugin__activate", 
    "_SubPlugin__clearDurationCallback", 
    "_SubPlugin__inactivate", 
    "_SubPlugin__onSettingsChanged", 
    "_SubPlugin__runStageCooldown", 
    "_SubPlugin__settingsCore", 
    "_buildExitContext", 
    "_finishStage", 
    "_getActionTime", 
    "_getNextStage", 
    "_isEnabled", 
    "_onActivate", 
    "_onEnableChanged", 
    "_ownPosition", 
    "_ownVehicle", 
    "_preInitialize", 
    "_update", 
    "beforeDestroy", 
    "canDestroy", 
    "config", 
    "dataMgr", 
    "destroy", 
    "initialize", 
    "isActive", 
    "isReadyToDestroy", 
    "stage", 
    "update", 
    "updateStage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._SubPlugin__activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._SubPlugin__clearDurationCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._SubPlugin__inactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._SubPlugin__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._SubPlugin__runStageCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._buildExitContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nextStage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._finishStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._getActionTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._getNextStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._onActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._onEnableChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._ownPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._ownVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._preInitialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataMgr, stageData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.beforeDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.canDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.dataMgr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, dataMgr, stageData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.isReadyToDestroy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.stage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.updateStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, stage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginArrival

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_NEXT_STAGE", 
    "_STAGE", 
    "_buildExitContext", 
    "_preInitialize"
  ], 
  "bases": [
    "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginArrival._buildExitContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nextStage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginArrival"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginArrival._preInitialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataMgr, stageData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginArrival"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_NEXT_STAGE", 
    "_STAGE", 
    "_buildExitContext", 
    "_finishStage", 
    "_update"
  ], 
  "bases": [
    "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing._buildExitContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nextStage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing._finishStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin._W2GT_BATTLE_ZONE_TYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

W2GT_BATTLE_ZONE

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.w2gt.w2gt_plugin.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.defaultdict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.isPointInsidePolygonByRayTracing

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (point, polygon)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_plugin.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.controllers.w2gt.w2gt_plugin.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin.defaultdict - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.defaultdict.copy (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginArrival - **INHERITS** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginArrival - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginArrival._buildExitContext (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginArrival - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginArrival._preInitialize (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__onRandomEventStarted (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._isEnabled (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__onSettingsChanged (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__initializeGui (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__finishGui (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__getComponent (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin.updateStage (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin.initialize (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__onEnableChanged (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__updateZones (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin.clear (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin.updatePeriod (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__updateSubPlugin (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__changeSubPlugin (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__addSubPlugin (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin.setDestroyed (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__destroyWaitedSubPlugins (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin.initialize (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__removeSubPlugin (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__updateStage (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__notify (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin.clear (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__getInitialStage (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__setupStage (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__onSubPluginStageChanged (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin - **IMPORTS** -> enum (Runtime module namespace reference)
- gui.battle_control.controllers.w2gt.w2gt_plugin._StageData - **INHERITS** -> gui.battle_control.controllers.w2gt.w2gt_plugin._StageData (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin._StageData - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._StageData.getNextStageStartTime (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._StageData - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._StageData.passedTime (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._StageData - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._StageData.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.GAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin.MarkerType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin.MarkerType - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.MarkerType._member_type_ (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.MarkerType - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.MarkerType.getEnumValueByName (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GT_STAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.w2gt.w2gt_plugin.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin.SimpleNotifier - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager.hasAnyListener (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager.clear (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager.register (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._update (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.beforeDestroy (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._getActionTime (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._finishStage (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._preInitialize (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._ownVehicle (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._SubPlugin__clearDurationCallback (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._SubPlugin__runStageCooldown (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._getNextStage (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._buildExitContext (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._onActivate (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.destroy (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.config (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._isEnabled (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.isReadyToDestroy (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.update (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.canDestroy (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.dataMgr (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._SubPlugin__inactivate (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.initialize (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.isActive (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.stage (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._ownPosition (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._SubPlugin__onSettingsChanged (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._SubPlugin__activate (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._onEnableChanged (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.updateStage (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing - **INHERITS** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing._finishStage (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing._update (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing._buildExitContext (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.isReady (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.applySetting (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.fini (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.packSettings (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.clear (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.init (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.getSetting (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.storages (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.options (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.applySettings (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.STAGE - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin.STAGE - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.STAGE._member_type_ (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.STAGE - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.STAGE.hasValue (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.w2gt.w2gt_plugin.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin.Event - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_plugin.Event.clear (Runtime class dictionary)