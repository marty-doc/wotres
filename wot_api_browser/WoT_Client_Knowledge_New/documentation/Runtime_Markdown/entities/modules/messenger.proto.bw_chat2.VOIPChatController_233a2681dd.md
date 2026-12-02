# messenger.proto.bw_chat2.VOIPChatController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/messenger.proto.bw_chat2.VOIPChatController
- **Objects:** 74
- **Updated:** 2026-12-02 11:21:56

## Objects

### messenger.proto.bw_chat2.VOIPChatController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/bw_chat2/VOIPChatController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "ACTION_MESSAGE_TYPE", 
    "ARENA_BONUS_TYPE_IDS", 
    "BattleReplay", 
    "BigWorld", 
    "ClientActionMessage", 
    "CommandMapping", 
    "EVENT_BUS_SCOPE", 
    "GUI_SETTINGS", 
    "GameEvent", 
    "ISettingsCore", 
    "IVOIPChatController", 
    "LOG_WARNING", 
    "R", 
    "SOUND", 
    "VOIP", 
    "VOIPChatController", 
    "VOIP_SUPPORTED_API", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "g_eventBus", 
    "g_messengerEvents", 
    "getReadableKey"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.ACTION_MESSAGE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "COMMENDATIONS", 
    "DYN_SQUAD", 
    "ERROR", 
    "FAIRPLAY_WARNING", 
    "PLAYER", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getMessage", 
    "getType", 
    "setMessage"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatMessage"
  ]
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage.setMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.EVENT_BUS_SCOPE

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

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.VOIPChatController.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.VOIPChatController.GameEvent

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

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore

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

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, User Interface, Resources and Configuration

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Equipment and Consumables, Resources and Configuration

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "enableCurrentChannel", 
    "invalidateInitialization", 
    "isCurrentChannelEnabled", 
    "isPlayerSpeaking", 
    "isReady", 
    "isVOIPEnabled", 
    "isVivox", 
    "requestCaptureDevices", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.enableCurrentChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.invalidateInitialization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Security and Validation

### messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.isCurrentChannelEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.isPlayerSpeaking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.isVivox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.requestCaptureDevices

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Client-Server Communication, Missions and Objectives

### messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Logging and Diagnostics

### messenger.proto.bw_chat2.VOIPChatController.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### messenger.proto.bw_chat2.VOIPChatController.SOUND

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "ALT_VOICES", 
    "AMBIENT", 
    "ARTY_SHOT_ALERT_SOUND", 
    "BASS_BOOST", 
    "CAPTURE_DEVICES", 
    "DETECTION_ALERT_SOUND", 
    "EFFECTS", 
    "GAME_EVENT_AMBIENT", 
    "GAME_EVENT_EFFECTS", 
    "GAME_EVENT_GUI", 
    "GAME_EVENT_MUSIC", 
    "GAME_EVENT_VEHICLES", 
    "GAME_EVENT_VOICE", 
    "GUI", 
    "LOW_QUALITY", 
    "MASTER", 
    "MASTER_TOGGLE", 
    "MUSIC", 
    "MUSIC_HANGAR", 
    "NATIONS_VOICES", 
    "NIGHT_MODE", 
    "PHYSICS_QUALITY", 
    "SOUND_DEVICE", 
    "SOUND_QUALITY", 
    "SOUND_QUALITY_VISIBLE", 
    "SOUND_SPEAKERS", 
    "SUBTITLES", 
    "VEHICLES", 
    "VOICE_NOTIFICATION", 
    "VOIP_ENABLE", 
    "VOIP_ENABLE_CHANNEL", 
    "VOIP_MASTER", 
    "VOIP_MASTER_FADE", 
    "VOIP_MIC", 
    "VOIP_SUPPORTED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Social Features and Communication, Sound and Audio, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_VOIPChatController__applyUserSettings", 
    "_VOIPChatController__callbacks", 
    "_VOIPChatController__captureDevicesCallbacks", 
    "_VOIPChatController__captureDevicesResponse", 
    "_VOIPChatController__failedResponse", 
    "_VOIPChatController__initResponse", 
    "_VOIPChatController__initialize", 
    "_VOIPChatController__initializeSettings", 
    "_VOIPChatController__onCaptureDeviceSet", 
    "_VOIPChatController__onJoinedChannel", 
    "_VOIPChatController__onLeftChannel", 
    "_VOIPChatController__onPlayerSpeaking", 
    "_VOIPChatController__onToggleChannelEnabled", 
    "_VOIPChatController__showMessage", 
    "enableCurrentChannel", 
    "invalidateInitialization", 
    "invalidateMicrophoneMute", 
    "isCurrentChannelEnabled", 
    "isPlayerSpeaking", 
    "isReady", 
    "isVOIPEnabled", 
    "isVivox", 
    "requestCaptureDevices", 
    "setMicrophoneMute", 
    "settingsCore", 
    "start", 
    "stop"
  ], 
  "bases": [
    "messenger.proto.interfaces.IVOIPChatController"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__applyUserSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__captureDevicesResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Client-Server Communication

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__failedResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__initResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__initializeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__onCaptureDeviceSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deviceName, success)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__onJoinedChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel, isTestChannel, isRejoin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__onLeftChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel, wasTestChannel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__onPlayerSpeaking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID, isSpeak)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__onToggleChannelEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__showMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (enable, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.enableCurrentChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.invalidateInitialization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Security and Validation

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.invalidateMicrophoneMute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Security and Validation

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.isCurrentChannelEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.isPlayerSpeaking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.isVivox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.requestCaptureDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Client-Server Communication, Missions and Objectives

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.setMicrophoneMute

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.VOIP_SUPPORTED_API

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LIVEKIT", 
    "VIVOX"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Equipment and Consumables

### messenger.proto.bw_chat2.VOIPChatController.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Platform and System Integration

### messenger.proto.bw_chat2.VOIPChatController.getReadableKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

## Relationships

- messenger.proto.bw_chat2.VOIPChatController.SOUND - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatController.GameEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.clearStorages (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore - **DECLARES_PROPERTY** -> messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.isReady (Runtime property descriptor)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.revertSettings (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.applySetting (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.fini (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.applyStorages (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore - **DECLARES_PROPERTY** -> messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.interfaceScale (Runtime property descriptor)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.packSettings (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.isSettingChanged (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore - **DECLARES_PROPERTY** -> messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.serverSettings (Runtime property descriptor)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.init (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.previewSetting (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.getSetting (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.getApplyMethod (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore - **DECLARES_PROPERTY** -> messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.storages (Runtime property descriptor)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore - **DECLARES_PROPERTY** -> messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.options (Runtime property descriptor)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.applySettings (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.confirmChanges (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIP_SUPPORTED_API - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatController - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController - **INHERITS** -> messenger.proto.interfaces.IVOIPChatController (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__onLeftChannel (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__onCaptureDeviceSet (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.isReady (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__showMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.isVivox (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.setMicrophoneMute (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__failedResponse (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.invalidateInitialization (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.stop (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__onToggleChannelEnabled (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__onPlayerSpeaking (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.isPlayerSpeaking (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__onJoinedChannel (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.isCurrentChannelEnabled (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.isVOIPEnabled (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.enableCurrentChannel (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__initializeSettings (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__captureDevicesResponse (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__initialize (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.start (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__initResponse (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.requestCaptureDevices (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.invalidateMicrophoneMute (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__applyUserSettings (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- messenger.proto.bw_chat2.VOIPChatController - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- messenger.proto.bw_chat2.VOIPChatController - **IMPORTS** -> VOIP (Runtime module namespace reference)
- messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage - **INHERITS** -> messenger.proto.interfaces.IChatMessage (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage.getMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage.setMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage.getType (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.isVivox (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.stop (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.requestCaptureDevices (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.invalidateInitialization (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.start (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.isReady (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.isPlayerSpeaking (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.isCurrentChannelEnabled (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.isVOIPEnabled (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.enableCurrentChannel (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- messenger.proto.bw_chat2.VOIPChatController - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- messenger.proto.bw_chat2.VOIPChatController - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- messenger.proto.bw_chat2.VOIPChatController.ACTION_MESSAGE_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatController.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)