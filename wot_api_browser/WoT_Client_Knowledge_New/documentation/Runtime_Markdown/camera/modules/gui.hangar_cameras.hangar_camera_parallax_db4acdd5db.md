# gui.hangar_cameras.hangar_camera_parallax

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Camera and View
- **Identifier:** REPL://module/gui.hangar_cameras.hangar_camera_parallax
- **Objects:** 69
- **Updated:** 2026-12-02 11:05:56

## Objects

### gui.hangar_cameras.hangar_camera_parallax

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/hangar_cameras/hangar_camera_parallax.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BigWorld", 
    "CallbackDelayer", 
    "CameraRelatedEvents", 
    "EVENT_BUS_SCOPE", 
    "GAME", 
    "GUI", 
    "HangarCameraParallax", 
    "ISettingsCore", 
    "Keys", 
    "Math", 
    "TimeDeltaMeter", 
    "Waiting", 
    "Windowing", 
    "cubicEasing", 
    "dependency", 
    "g_eventBus", 
    "g_keyEventHandlers", 
    "linearEasing", 
    "math_utils"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.hangar_cameras.hangar_camera_parallax.CameraRelatedEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CAMERA_ENTITY_UPDATED", 
    "FORCE_DISABLE_CAMERA_MOVEMENT", 
    "FORCE_DISABLE_IDLE_PARALAX_MOVEMENT", 
    "IDLE_CAMERA", 
    "LOBBY_VIEW_MOUSE_MOVE", 
    "ON_RESIZE", 
    "VEHICLE_LOADING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.GAME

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CURSOR_POSITION_CLAMP_VALUE", 
    "MAX_DT", 
    "_HangarCameraParallax__checkToSkipUpdate", 
    "_HangarCameraParallax__getClampedCursor", 
    "_HangarCameraParallax__handleIdleCameraActivation", 
    "_HangarCameraParallax__handleKeyEvent", 
    "_HangarCameraParallax__onForceDisable", 
    "_HangarCameraParallax__onSettingsChanged", 
    "_HangarCameraParallax__update", 
    "activate", 
    "deactivate", 
    "destroy", 
    "initialize", 
    "isActive", 
    "onWindowAccessibilityChanged", 
    "setEnabled", 
    "settingsCore"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer", 
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__checkToSkipUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__getClampedCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__handleIdleCameraActivation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__onForceDisable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, distanceDelta, angelsDelta, smoothing)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.onWindowAccessibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAccessible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.setEnabled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.hangar_camera_parallax.TimeDeltaMeter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "measureDeltaTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.TimeDeltaMeter.measureDeltaTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.TimeDeltaMeter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.hangar_cameras.hangar_camera_parallax.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.cubicEasing

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (delta, position)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_parallax.linearEasing

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (delta, position)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

## Relationships

- gui.hangar_cameras.hangar_camera_parallax.TimeDeltaMeter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_parallax.TimeDeltaMeter - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.TimeDeltaMeter.measureDeltaTime (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore - **DECLARES_PROPERTY** -> gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.isReady (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.applySetting (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.fini (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore - **DECLARES_PROPERTY** -> gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.packSettings (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.clear (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore - **DECLARES_PROPERTY** -> gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.init (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.getSetting (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore - **DECLARES_PROPERTY** -> gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.storages (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore - **DECLARES_PROPERTY** -> gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.options (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.applySettings (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.CameraRelatedEvents - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_parallax - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_parallax - **IMPORTS** -> Keys (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_parallax.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_parallax.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_parallax.Waiting - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.Waiting.cancelCallback (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.Waiting.isOpened (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.Waiting.rollback (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.Waiting.show (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.Waiting.isResumeLocked (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.Waiting.snapshort (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.Waiting.close (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.Waiting.hide (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.Waiting.resume (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.Waiting.isSuspended (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.Waiting.isVisible (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.Waiting.suspend (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.Waiting.getWaiting (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.Waiting.getWaitingView (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax - **IMPORTS** -> math_utils (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer.destroy (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.GAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_parallax - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_parallax - **IMPORTS** -> GUI (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_parallax - **IMPORTS** -> Windowing (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_parallax - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax - **INHERITS** -> helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__onSettingsChanged (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.setEnabled (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.activate (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__checkToSkipUpdate (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__handleKeyEvent (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__onForceDisable (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.initialize (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__handleIdleCameraActivation (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.isActive (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.deactivate (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__update (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__getClampedCursor (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.destroy (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.onWindowAccessibilityChanged (Runtime class dictionary)