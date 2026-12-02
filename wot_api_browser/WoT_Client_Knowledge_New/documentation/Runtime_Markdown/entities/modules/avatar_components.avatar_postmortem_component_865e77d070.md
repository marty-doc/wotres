# avatar_components.avatar_postmortem_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/avatar_components.avatar_postmortem_component
- **Objects:** 146
- **Updated:** 2026-12-02 10:57:27

## Objects

### avatar_components.avatar_postmortem_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/avatar_components/avatar_postmortem_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AvatarPostmortemComponent", 
    "BattleReplay", 
    "CTRL_MODE_NAME", 
    "DEFAULT_POSTMORTEM_SETTINGS", 
    "GAME", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "POSTMORTEM_MODIFIERS", 
    "PostMortemControlMode", 
    "RM_STATE", 
    "SimulatedVehicleType", 
    "_TRAJECTORY_PROGRESS_DELAY", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.AvatarPostmortemComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_AvatarPostmortemComponent__applyPostMortemSettings", 
    "_AvatarPostmortemComponent__onSettingsSyncCompleted", 
    "_AvatarPostmortemComponent__setGameMode", 
    "_guiSessionProvider", 
    "_lobbyContext", 
    "deadOnReconnection", 
    "destroy", 
    "getNextControlMode", 
    "handleKey", 
    "isPostmortemFeatureEnabled", 
    "isPostmortemModificationActive", 
    "isSimpleDeathCam", 
    "onBecomeNonPlayer", 
    "onBecomePlayer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.AvatarPostmortemComponent._AvatarPostmortemComponent__applyPostMortemSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.AvatarPostmortemComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### avatar_components.avatar_postmortem_component.AvatarPostmortemComponent._AvatarPostmortemComponent__onSettingsSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.AvatarPostmortemComponent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### avatar_components.avatar_postmortem_component.AvatarPostmortemComponent._AvatarPostmortemComponent__setGameMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.AvatarPostmortemComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.deadOnReconnection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "avatar_components.avatar_postmortem_component.AvatarPostmortemComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.AvatarPostmortemComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.getNextControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.AvatarPostmortemComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.AvatarPostmortemComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.isPostmortemFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.AvatarPostmortemComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.isPostmortemModificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature, constraint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.AvatarPostmortemComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.isSimpleDeathCam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.AvatarPostmortemComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.onBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.AvatarPostmortemComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.onBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.AvatarPostmortemComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.CTRL_MODE_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.GAME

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

**Additional Topics:** Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.IBattleSessionProvider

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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### avatar_components.avatar_postmortem_component.POSTMORTEM_MODIFIERS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "DEATHFREECAM", 
    "DISABLE_TANK_CYCLE", 
    "DISABLE_TANK_TARGET_FOLLOW", 
    "ENABLED_IF_NO_ALLY", 
    "FORCED_IF_NO_LIVES", 
    "KILLCAM", 
    "POSTMORTEM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 61, 
  "attribute_names": [
    "OBSERVE_VEH_DATA", 
    "_IS_POSTMORTEM_DELAY_ENABLED", 
    "_PostMortemControlMode__CAM_FLUENCY", 
    "_PostMortemControlMode__aimOffset", 
    "_PostMortemControlMode__canSwitchVehicle", 
    "_PostMortemControlMode__connectToArena", 
    "_PostMortemControlMode__disconnectFromArena", 
    "_PostMortemControlMode__doPreBind", 
    "_PostMortemControlMode__fakeSwitchToVehicle", 
    "_PostMortemControlMode__finishCameraTransition", 
    "_PostMortemControlMode__getCameraTransitionDuration", 
    "_PostMortemControlMode__getInitialVehicleID", 
    "_PostMortemControlMode__getValidVehicleID", 
    "_PostMortemControlMode__getVehicleMatrix", 
    "_PostMortemControlMode__handleVehicleChange", 
    "_PostMortemControlMode__hasCameraTransitionDuration", 
    "_PostMortemControlMode__isVehicleSwitchFailed", 
    "_PostMortemControlMode__onArenaVehicleKilled", 
    "_PostMortemControlMode__onPeriodChange", 
    "_PostMortemControlMode__onRespawnInfoUpdated", 
    "_PostMortemControlMode__onVehicleFeedbackReceived", 
    "_PostMortemControlMode__onVehicleLeaveWorld", 
    "_PostMortemControlMode__processRespawn", 
    "_PostMortemControlMode__resetSwitchType", 
    "_PostMortemControlMode__setCurrentVehicleID", 
    "_PostMortemControlMode__startPostmortemDelay", 
    "_PostMortemControlMode__switch", 
    "_PostMortemControlMode__switchToVehicle", 
    "_PostMortemControlMode__switchToViewpoint", 
    "_PostMortemControlMode__transitionToCurrentVehicle", 
    "_destroyPostmortemDelay", 
    "_isPostmortemDelayEnabled", 
    "_onMatrixBound", 
    "_onPostmortemDelayStart", 
    "_onPostmortemDelayStop", 
    "_switchToCtrlMode", 
    "aimingMode", 
    "altTargetMode", 
    "camera", 
    "create", 
    "curPostmortemDelay", 
    "curVehicleID", 
    "destroy", 
    "disable", 
    "enable", 
    "getIsPostmortemDelayEnabled", 
    "guiSessionProvider", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isEnabled", 
    "isSelfVehicle", 
    "onRecreateDevice", 
    "onSwitchViewpoint", 
    "prerequisites", 
    "selectPlayer", 
    "selectViewPoint", 
    "setGUIVisible", 
    "setIsPostmortemDelayEnabled"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode.OBSERVE_VEH_DATA

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

OBSERVE_VEH_DATA(isAlive, level, type, vehicleName, playerName, isSquadMan, id, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__canSwitchVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__connectToArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__disconnectFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__doPreBind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__fakeSwitchToVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__finishCameraTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__getCameraTransitionDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sourceVehicleID, targetVehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__getInitialVehicleID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__getValidVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__getVehicleMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__handleVehicleChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__hasCameraTransitionDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__isVehicleSwitchFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__onArenaVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__onPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__onRespawnInfoUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, vehicleID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__onVehicleLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__processRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__resetSwitchType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__setCurrentVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newVehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__startPostmortemDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__switch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__switchToVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__switchToViewpoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, toId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__transitionToCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### avatar_components.avatar_postmortem_component.PostMortemControlMode._destroyPostmortemDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode._isPostmortemDelayEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### avatar_components.avatar_postmortem_component.PostMortemControlMode._onMatrixBound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStatic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode._onPostmortemDelayStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, killerVehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### avatar_components.avatar_postmortem_component.PostMortemControlMode._onPostmortemDelayStop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### avatar_components.avatar_postmortem_component.PostMortemControlMode._switchToCtrlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode.aimingMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode.altTargetMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode.camera

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode.curPostmortemDelay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### avatar_components.avatar_postmortem_component.PostMortemControlMode.curVehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode.getIsPostmortemDelayEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### avatar_components.avatar_postmortem_component.PostMortemControlMode.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode.isSelfVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### avatar_components.avatar_postmortem_component.PostMortemControlMode.onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode.onSwitchViewpoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, cameraPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### avatar_components.avatar_postmortem_component.PostMortemControlMode.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode.selectPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode.selectViewPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pointID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### avatar_components.avatar_postmortem_component.PostMortemControlMode.setGUIVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.PostMortemControlMode.setIsPostmortemDelayEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### avatar_components.avatar_postmortem_component.RM_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "NAMES", 
    "NOT_RECOVERING", 
    "PERMANENTLY_BLOCKED_FROM_RECOVERING", 
    "RECOVERING", 
    "RECOVERING_RESPAWNING", 
    "TEMPORARILY_BLOCKED_FROM_RECOVERING", 
    "TEMPORARILY_BLOCKED_RECOVER_TRY"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### avatar_components.avatar_postmortem_component.SimulatedVehicleType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ATTACKER", 
    "PLAYER", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### avatar_components.avatar_postmortem_component._TRAJECTORY_PROGRESS_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Timers and Scheduling

### avatar_components.avatar_postmortem_component._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

## Relationships

- avatar_components.avatar_postmortem_component - **IMPORTS** -> logging (Runtime module namespace reference)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **INHERITS** -> AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode.handleKeyEvent (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._onPostmortemDelayStart (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._switchToCtrlMode (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode.handleMouseEvent (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__connectToArena (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__getVehicleMatrix (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode.selectViewPoint (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode.selectPlayer (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__isVehicleSwitchFailed (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__switchToVehicle (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode.isSelfVehicle (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__onVehicleFeedbackReceived (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode.onSwitchViewpoint (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__switch (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__getValidVehicleID (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode.create (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._destroyPostmortemDelay (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_PROPERTY** -> avatar_components.avatar_postmortem_component.PostMortemControlMode.camera (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__handleVehicleChange (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__canSwitchVehicle (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__transitionToCurrentVehicle (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode.destroy (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._onMatrixBound (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__finishCameraTransition (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__switchToViewpoint (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode.enable (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode.setGUIVisible (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__resetSwitchType (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__setCurrentVehicleID (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__fakeSwitchToVehicle (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode.OBSERVE_VEH_DATA (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._isPostmortemDelayEnabled (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode.getIsPostmortemDelayEnabled (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode.disable (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__processRespawn (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__onRespawnInfoUpdated (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__onArenaVehicleKilled (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__onPeriodChange (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__getCameraTransitionDuration (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__startPostmortemDelay (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__disconnectFromArena (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__onVehicleLeaveWorld (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__hasCameraTransitionDuration (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode.prerequisites (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_PROPERTY** -> avatar_components.avatar_postmortem_component.PostMortemControlMode.altTargetMode (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._onPostmortemDelayStop (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__getInitialVehicleID (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode.setIsPostmortemDelayEnabled (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode.onRecreateDevice (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__doPreBind (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_PROPERTY** -> avatar_components.avatar_postmortem_component.PostMortemControlMode.curPostmortemDelay (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_PROPERTY** -> avatar_components.avatar_postmortem_component.PostMortemControlMode.aimingMode (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_PROPERTY** -> avatar_components.avatar_postmortem_component.PostMortemControlMode.curVehicleID (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.PostMortemControlMode - **DECLARES_PROPERTY** -> avatar_components.avatar_postmortem_component.PostMortemControlMode.isEnabled (Runtime property descriptor)
- avatar_components.avatar_postmortem_component - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- avatar_components.avatar_postmortem_component.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_postmortem_component.POSTMORTEM_MODIFIERS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_postmortem_component - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- avatar_components.avatar_postmortem_component - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- avatar_components.avatar_postmortem_component.GAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- avatar_components.avatar_postmortem_component.AvatarPostmortemComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_postmortem_component.AvatarPostmortemComponent - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.isPostmortemModificationActive (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.AvatarPostmortemComponent - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.onBecomeNonPlayer (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.AvatarPostmortemComponent - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.getNextControlMode (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.AvatarPostmortemComponent - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.AvatarPostmortemComponent._AvatarPostmortemComponent__applyPostMortemSettings (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.AvatarPostmortemComponent - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.AvatarPostmortemComponent._AvatarPostmortemComponent__setGameMode (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.AvatarPostmortemComponent - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.AvatarPostmortemComponent._AvatarPostmortemComponent__onSettingsSyncCompleted (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.AvatarPostmortemComponent - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.isPostmortemFeatureEnabled (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.AvatarPostmortemComponent - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.isSimpleDeathCam (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.AvatarPostmortemComponent - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.handleKey (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.AvatarPostmortemComponent - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.destroy (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.AvatarPostmortemComponent - **DECLARES_PROPERTY** -> avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.deadOnReconnection (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.AvatarPostmortemComponent - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.onBecomePlayer (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.getCredentials (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.getRegionCode (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.getServerSettings (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_PROPERTY** -> avatar_components.avatar_postmortem_component.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.isAccountComplete (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.getPeripheryName (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.setCredentials (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.update (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.setServerSettings (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.setAccountComplete (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.getBattlesCount (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.clear (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.getGuiCtx (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_PROPERTY** -> avatar_components.avatar_postmortem_component.ILobbyContext.collectUiStats (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.ILobbyContext - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.SimulatedVehicleType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.dynamic (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.battleCache (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.start (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.exit (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.stop (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.shared (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.invitations (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.getCtx (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.avatar_postmortem_component.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)