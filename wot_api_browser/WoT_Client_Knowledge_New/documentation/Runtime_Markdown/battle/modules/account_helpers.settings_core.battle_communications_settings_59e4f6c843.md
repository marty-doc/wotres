# account_helpers.settings_core.battle_communications_settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/account_helpers.settings_core.battle_communications_settings
- **Objects:** 107
- **Updated:** 2026-12-02 10:57:16

## Objects

### account_helpers.settings_core.battle_communications_settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/settings_core/battle_communications_settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BattleCommStorageKeys", 
    "BattleCommunicationSettings", 
    "BattleReplay", 
    "Event", 
    "IBattleCommunicationsSettings", 
    "IBattleSessionProvider", 
    "ISettingsCache", 
    "ISettingsCore", 
    "WidgetType", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.BattleCommStorageKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ENABLE_BATTLE_COMMUNICATION", 
    "ENABLE_COMMENDATIONS_FEEDBACK", 
    "SHOW_BASE_MARKERS", 
    "SHOW_CALLOUT_MESSAGES", 
    "SHOW_COM_IN_PLAYER_LIST", 
    "SHOW_LOCATION_MARKERS", 
    "SHOW_STICKY_MARKERS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_avatarBecomePlayerHandler", 
    "_coreEnabled", 
    "_coreSettingsChangeHandler", 
    "_enableCommendationsFeedback", 
    "_isEnabled", 
    "_onSettingsReady", 
    "_quitBattleHandler", 
    "_resolveEnabled", 
    "_sessionProvider", 
    "_settingsCache", 
    "_settingsCore", 
    "_showBaseMarkers", 
    "_showCalloutMessages", 
    "_showInPlayerList", 
    "_showLocationMarkers", 
    "_showStickyMarkers", 
    "_vseSettingsChangeHandler", 
    "fini", 
    "init", 
    "isEnabled", 
    "onChanged", 
    "showBaseMarkers", 
    "showCalloutMessages", 
    "showCommendationsFeedbackOnReceive", 
    "showInPlayerList", 
    "showLocationMarkers", 
    "showStickyMarkers"
  ], 
  "bases": [
    "skeletons.account_helpers.settings_core.IBattleCommunicationsSettings"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._avatarBecomePlayerHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Resources and Configuration

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._coreEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._coreSettingsChangeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._onSettingsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._quitBattleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._resolveEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._vseSettingsChangeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.showBaseMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.showCalloutMessages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.showCommendationsFeedbackOnReceive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.showInPlayerList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.showLocationMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.showStickyMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.battle_communications_settings.Event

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.battle_communications_settings.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "fini", 
    "init", 
    "isEnabled", 
    "onChanged", 
    "showBaseMarkers", 
    "showCalloutMessages", 
    "showCommendationsFeedbackOnReceive", 
    "showInPlayerList", 
    "showLocationMarkers", 
    "showStickyMarkers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.showBaseMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.showCalloutMessages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.showInPlayerList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.showLocationMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.showStickyMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Controls and Input, Resources and Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Security and Validation, Social Features and Communication

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, Vehicles

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, Vehicles

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, Vehicles

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, Vehicles

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, Vehicles

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.battle_communications_settings.ISettingsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "clear", 
    "delSettings", 
    "fini", 
    "getSectionSettings", 
    "getSetting", 
    "getVersion", 
    "init", 
    "isSynced", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "setSectionSettings", 
    "setSettings", 
    "setVersion", 
    "settings", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.delSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.getSectionSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Social Features and Communication

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.getSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.getVersion

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.isSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.setSectionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Social Features and Communication

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.setVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.battle_communications_settings.ISettingsCore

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.battle_communications_settings.WidgetType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ALLY_LIST", 
    "BATTLE_COMMUNICATION", 
    "CHAT", 
    "COUNTDOWN", 
    "ENEMY_LIST", 
    "MINIMAP", 
    "PRIMARY_OBJECTIVE", 
    "PROGRESS_COUNTER", 
    "RESPAWN_HUD", 
    "SECONDARY_OBJECTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.battle_communications_settings.WidgetType._member_type_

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
  "owner_class": "account_helpers.settings_core.battle_communications_settings.WidgetType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### account_helpers.settings_core.battle_communications_settings.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, Social Features and Communication

## Relationships

- account_helpers.settings_core.battle_communications_settings.BattleCommStorageKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings - **INHERITS** -> skeletons.account_helpers.settings_core.IBattleCommunicationsSettings (Runtime class __bases__)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings - **DECLARES_PROPERTY** -> account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.showCommendationsFeedbackOnReceive (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings - **DECLARES_PROPERTY** -> account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.showInPlayerList (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings - **DECLARES_PROPERTY** -> account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.showStickyMarkers (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.fini (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._vseSettingsChangeHandler (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._coreSettingsChangeHandler (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings - **DECLARES_PROPERTY** -> account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.showBaseMarkers (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings - **DECLARES_PROPERTY** -> account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.showCalloutMessages (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings - **DECLARES_PROPERTY** -> account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.isEnabled (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._onSettingsReady (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._avatarBecomePlayerHandler (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.init (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._quitBattleHandler (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings - **DECLARES_PROPERTY** -> account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.showLocationMarkers (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._coreEnabled (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._resolveEnabled (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.WidgetType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- account_helpers.settings_core.battle_communications_settings.WidgetType - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.WidgetType._member_type_ (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_PROPERTY** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.dynamic (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_PROPERTY** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.battleCache (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_PROPERTY** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.start (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.exit (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_PROPERTY** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.stop (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_PROPERTY** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.shared (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_PROPERTY** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.invitations (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.getCtx (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- account_helpers.settings_core.battle_communications_settings - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCache.setSettings (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCache.update (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCache.fini (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCache.getVersion (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCache.setVersion (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache - **DECLARES_PROPERTY** -> account_helpers.settings_core.battle_communications_settings.ISettingsCache.waitForSync (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache - **DECLARES_PROPERTY** -> account_helpers.settings_core.battle_communications_settings.ISettingsCache.settings (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCache.clear (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCache.setSectionSettings (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCache.getSetting (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCache.isSynced (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCache.getSectionSettings (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCache.init (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCache.delSettings (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.showCalloutMessages (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.showInPlayerList (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.isEnabled (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.showBaseMarkers (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.showStickyMarkers (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.fini (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.init (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.showLocationMarkers (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings - **IMPORTS** -> typing (Runtime module namespace reference)
- account_helpers.settings_core.battle_communications_settings - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- account_helpers.settings_core.battle_communications_settings.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- account_helpers.settings_core.battle_communications_settings.Event - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.Event.clear (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCore.clearStorages (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore - **DECLARES_PROPERTY** -> account_helpers.settings_core.battle_communications_settings.ISettingsCore.isReady (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCore.revertSettings (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCore.applySetting (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCore.fini (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCore.applyStorages (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore - **DECLARES_PROPERTY** -> account_helpers.settings_core.battle_communications_settings.ISettingsCore.interfaceScale (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCore.packSettings (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCore.isSettingChanged (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCore.clear (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore - **DECLARES_PROPERTY** -> account_helpers.settings_core.battle_communications_settings.ISettingsCore.serverSettings (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCore.init (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCore.previewSetting (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCore.getSetting (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCore.getApplyMethod (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore - **DECLARES_PROPERTY** -> account_helpers.settings_core.battle_communications_settings.ISettingsCore.storages (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore - **DECLARES_PROPERTY** -> account_helpers.settings_core.battle_communications_settings.ISettingsCore.options (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCore.applySettings (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.battle_communications_settings.ISettingsCore.confirmChanges (Runtime class dictionary)