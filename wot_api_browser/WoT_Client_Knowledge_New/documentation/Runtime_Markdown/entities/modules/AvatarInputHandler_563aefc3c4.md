# AvatarInputHandler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/AvatarInputHandler
- **Objects:** 302
- **Updated:** 2026-12-02 10:56:37

## Objects

### AvatarInputHandler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 118, 
  "attribute_names": [
    "AIH_COMMANDS_DESC_MAP", 
    "AIMING_MODE", 
    "ARENA_BONUS_TYPE_CAPS", 
    "ARENA_PERIOD", 
    "AimingSystems", 
    "ArcadeCamera", 
    "ArmorFlashlightControl", 
    "ArtyCamera", 
    "AvatarInputDebug", 
    "AvatarInputHandler", 
    "BattleReplay", 
    "BigWorld", 
    "CGF", 
    "CallbackDelayer", 
    "CommandMapping", 
    "ComponentController", 
    "ComponentDescriptor", 
    "DISABLE_CTRL_SWITCH_CAPS_MAP", 
    "DualGunCamera", 
    "DualGunController", 
    "DynamicCameraSettings", 
    "DynamicCameras", 
    "Event", 
    "FLRandomReserves", 
    "GUI_CTRL_MODE_FLAG", 
    "GUI_SETTINGS", 
    "GenericComponents", 
    "IAppLoader", 
    "INPUT_HANDLER_CFG", 
    "ISettingsCore", 
    "Input", 
    "InputLayer", 
    "Keys", 
    "LOG_CURRENT_EXCEPTION", 
    "MAP_CASE_MODES", 
    "MapCaseMode", 
    "Math", 
    "OVERWRITE_CTRLS_DESC_MAP", 
    "PostmortemDelay", 
    "PrebattleHighlightsCommandsSetup", 
    "PrebattleSetupsControl", 
    "RadarControl", 
    "RemoteCameraSender", 
    "ResMgr", 
    "RespawnDeathMode", 
    "SiegeModeControl", 
    "SiegeModeNotifier", 
    "SniperAimingSystem", 
    "SniperCamera", 
    "StrategicCamera", 
    "StrategicCamerasInterpolator", 
    "TRIGGER_TYPE", 
    "TriggersManager", 
    "VehicleMechanicKeys", 
    "VehicleUpdateControl", 
    "VehicleUpgradePanelControl", 
    "VehiclesSelectionControlMode", 
    "VideoCamera", 
    "_ARTY_CTRL_TYPE", 
    "_BINDING_ID", 
    "_CONTROL_MODE_SWITCH_COOLDOWN", 
    "_CTRLS_DESC_MAP", 
    "_CTRLS_FIRST", 
    "_CTRL_MODE", 
    "_CTRL_MODES", 
    "_CTRL_TYPE", 
    "_DYNAMIC_CAMERAS", 
    "_FREE_AND_CHAT_SHORTCUT_CMD", 
    "_GUN_MARKER_FLAG", 
    "_GUN_MARKER_TYPE", 
    "_ShakeReason", 
    "_Targeting", 
    "_VertScreenshotCamera", 
    "_logger", 
    "absolute_import", 
    "addEmptyIfNotExits", 
    "aih_constants", 
    "aih_global_binding", 
    "cameras", 
    "collectPrebattleCtrlMode", 
    "commands", 
    "constants", 
    "control_modes", 
    "createDevCommandsControl", 
    "createMechanicControls", 
    "dependency", 
    "disableShotPointCache", 
    "division", 
    "functools", 
    "g_guiResetters", 
    "gui_event_dispatcher", 
    "gun_marker_ctrl", 
    "hasVehicleDescrMechanic", 
    "keys_handlers", 
    "kill_cam_camera", 
    "kill_cam_mode_helpers", 
    "kill_cam_modes", 
    "logging", 
    "math", 
    "player_notifications", 
    "remote_camera_sender", 
    "rotating_cursor_camera", 
    "royaleBonusCap", 
    "settings", 
    "spg_marker_helpers", 
    "steel_hunter_control_modes", 
    "twin_gun_camera", 
    "typing", 
    "vehicles_selection_mode", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AIMING_MODE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "SHOOTING", 
    "TARGET_LOCK", 
    "USER_DISABLED"
  ], 
  "bases": []
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.ARENA_BONUS_TYPE_CAPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 195, 
  "attribute_names": [
    "ACHIEVEMENT_CONDITIONS_EXT", 
    "ADDITIONAL_XP_POSTBATTLE", 
    "AFL_ENABLED", 
    "AI_ONLY_VICTORY", 
    "ALLY_STUN_PENALTY", 
    "ALLY_STUN_TEAM_KILL", 
    "ALLY_TEAM_KILL", 
    "ALL_TRACERS_VISIBLE", 
    "ANONYMIZER", 
    "ANONYMIZER_ENEMY_TEAM", 
    "ARENA_COMMANDS", 
    "ARENA_INFO", 
    "AUTOSHOOT_RELAXATION", 
    "AVATAR_QUESTS", 
    "BALANCE_BATTLE_MODIFIERS", 
    "BATTLEROYALE", 
    "BATTLE_NOTIFIER", 
    "BECOME_AN_OBSERVER_AFTER_DEATH", 
    "BOOSTERS", 
    "CLAN_BOOSTERS", 
    "COMMENDATIONS_LIVE_TAGS", 
    "COMMENDATIONS_MESSAGES", 
    "COMMON_CHAT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CONE_VISIBILITY", 
    "CREDITS", 
    "CREW_IMMUNE_TO_DAMAGE", 
    "CREW_XP", 
    "CUSTOMIZATION_PROGRESSION", 
    "CUSTOM_ALLY_DAMAGE_EFFECT", 
    "CYBERSPORT_RATING", 
    "DAILY_MULTIPLIED_XP", 
    "DAILY_QUESTS", 
    "DAMAGE_VEHICLE", 
    "DEATHZONES", 
    "DEATH_ZONES", 
    "DESTRUCTIBLE_ENTITIES", 
    "DETAILED_XP", 
    "DISABLE_ARENA_REUSE", 
    "DISABLE_ARTY_AIMING_MODE", 
    "DISABLE_AUTO_AIM", 
    "DISABLE_DEFAULT_SIXTH_SENSE", 
    "DISABLE_SNIPER_AIMING_MODE", 
    "DISABLE_TURRET_DETACH", 
    "DISABLE_VISUAL_SCRIPT", 
    "DOG_TAG", 
    "DONT_SHOW_BATTLE_RESULTS_IMMEDIATELY", 
    "DOSSIER_15X15", 
    "DOSSIER_30X30", 
    "DOSSIER_7X7", 
    "DOSSIER_ACHIEVEMENTS", 
    "DOSSIER_ACHIEVEMENTS_15X15", 
    "DOSSIER_ACHIEVEMENTS_7X7", 
    "DOSSIER_ACHIEVEMENTS_EPIC_BATTLE", 
    "DOSSIER_ACHIEVEMENTS_FALLOUT", 
    "DOSSIER_ACHIEVEMENTS_RANKED15X15", 
    "DOSSIER_ACHIEVEMENTS_RATED7X7", 
    "DOSSIER_ACHIEVEMENTS_SORTIE", 
    "DOSSIER_CLAN", 
    "DOSSIER_EPIC_BATTLE", 
    "DOSSIER_FALLOUT", 
    "DOSSIER_FORT_BATTLE", 
    "DOSSIER_GLOBAL_MAP", 
    "DOSSIER_KILL_LIST", 
    "DOSSIER_MARKS_ON_GUN", 
    "DOSSIER_MARK_OF_MASTERY", 
    "DOSSIER_MAX15X15", 
    "DOSSIER_MAX30X30", 
    "DOSSIER_MAX7X7", 
    "DOSSIER_MAXFALLOUT", 
    "DOSSIER_MAXFORTBATTLE", 
    "DOSSIER_MAXRANKED", 
    "DOSSIER_MAXRATED7X7", 
    "DOSSIER_MAXSORTIE", 
    "DOSSIER_MAX_EPIC_BATTLE", 
    "DOSSIER_RANKED", 
    "DOSSIER_RATED7X7", 
    "DOSSIER_SORTIE", 
    "DOSSIER_TOTAL", 
    "DYN_SQUADS", 
    "EPIC", 
    "EVENT_BOOSTERS", 
    "EXTENDED_SPG_MECHANICS", 
    "EXTERNAL_WINNER_PROCESSOR", 
    "FAIRPLAY", 
    "FLAG_MECHANICS", 
    "FOLLOW_WINNER", 
    "FORCE_AI", 
    "FORCE_DROWN", 
    "FORT_BATTLE", 
    "FREE_AMMO", 
    "FREE_BATTLE_RESOURCES", 
    "FREE_XP", 
    "GRINCH", 
    "HEALTH_BROADCAST", 
    "HIGHLIGHT_BOTS_AS_PLAYERS_IN_BC", 
    "HOLIDAY_OPS_BONUSES", 
    "INFINITE_AMMO", 
    "INTERACTIVE_STATS", 
    "IN_BATTLE_UPGRADES", 
    "IN_BATTLE_XP", 
    "LASER_SIGHT", 
    "LAST_STAND", 
    "LIFT_OVER", 
    "LOG_ALL_VEHICLES", 
    "LOOT", 
    "LOOT_DROP", 
    "MAPBOX", 
    "MATCHMAKER_STATS", 
    "META", 
    "MULTITEAMS", 
    "NOVICE_STATS", 
    "NO_ALLY_DAMAGE", 
    "NO_ART_PREPARATION", 
    "NO_EMPTY_VITAL_HISTORY", 
    "NO_PREBATTLE_MARKERS", 
    "NO_PREFAB_EFFECTS", 
    "NO_RECONNECT", 
    "NO_REMOVE_RENTED_STYLE", 
    "OBSERVER_INFO", 
    "OBSERVER_SEES_ALL", 
    "OVERRIDE_BONUS_CAPS", 
    "OVERTIME_MECHANIC", 
    "PET_SYSTEM_BONUSES", 
    "PIGGY_BANK_CREDITS", 
    "PIGGY_BANK_FREE_XP", 
    "PLAYER_RANK_MECHANICS", 
    "PLAYER_SATISFACTION_RATING", 
    "POINTS_OF_INTEREST", 
    "PREM_CREDITS", 
    "PREM_DYN_CURRENCIES", 
    "PREM_QUESTS", 
    "PREM_SQUAD_CREDITS", 
    "PREM_TMEN_XP", 
    "PREM_VEHICLE", 
    "PREM_XP", 
    "PRESTIGE_SYSTEM", 
    "PRESTIGE_SYSTEM_HUD", 
    "PRE_BATTLE_HIGHLIGHTS", 
    "PROTECTION_ZONE", 
    "QUESTS", 
    "RADAR", 
    "RAGE_MECHANICS", 
    "RANKED", 
    "RANSOM_IN", 
    "RANSOM_OUT", 
    "RECOVERY_MECHANIC", 
    "REFSYSTEM_20_BONUS", 
    "REF_SYSTEM_BONUS", 
    "RENT_BATTLES_COUNTED", 
    "REPAIR_MECHANICS", 
    "RESOURCE_POINTS", 
    "RESPAWN", 
    "RESULTS", 
    "REWARD_FOR_ACHIEVEMENT", 
    "RIGGED_BATTLE_PENALTY", 
    "ROLE_SYSTEM", 
    "RTS_COMPONENT", 
    "SAFE_TO_LEAVE", 
    "SECTOR_MECHANICS", 
    "SERVER_REPLAY", 
    "SPAM_PROTECTION", 
    "SPAWN_KEY_POINTS", 
    "SQUADS", 
    "SQUAD_MULTITEAMS", 
    "SQUAD_XP", 
    "STAT_TRACKERS_STATS", 
    "STEP_REPAIR_MECHANIC", 
    "SUPPORT_AI", 
    "SWITCH_SETUPS", 
    "TEAM_HEALTH_BAR", 
    "TKILL_RATING", 
    "TRIGGERS", 
    "VEHICLES_AREA_MARKER", 
    "VEHICLES_SPAWN_LIST_STORAGE", 
    "VEHICLE_IN_BATTLE_SELECTION", 
    "VEHICLE_NO_DAMAGE_FROM_STATICS", 
    "VEHICLE_REMOVAL", 
    "VICTORY_DEFEAT_MESSAGE", 
    "VISION_OVERRIDE", 
    "VPP_MODIFICATIONS", 
    "W2GT", 
    "WIN_POINTS_MECHANICS", 
    "WOT_PLUS_PRO_BOOST", 
    "XP", 
    "_ARENA_BONUS_TYPE_CAPS__RULES", 
    "_typeToCaps", 
    "check", 
    "checkAll", 
    "checkAny", 
    "get", 
    "init"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.ARENA_BONUS_TYPE_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.ARENA_BONUS_TYPE_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.ARENA_BONUS_TYPE_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.ARENA_BONUS_TYPE_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.ARENA_BONUS_TYPE_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.ARENA_PERIOD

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.ArmorFlashlightControl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_ArmorFlashlightControl__guiSessionProvider", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

**Additional Topics:** Armor and Protection, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.ArmorFlashlightControl.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ArmorFlashlightControl"
}

**Additional Topics:** Events and Handlers, Controls and Input, Armor and Protection, Equipment and Consumables

### AvatarInputHandler.AvatarInputDebug

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "_AvatarInputDebug__addAreaMarker", 
    "_AvatarInputDebug__addVehicleMarker", 
    "_AvatarInputDebug__bindAction", 
    "_AvatarInputDebug__breakLeftTrack", 
    "_AvatarInputDebug__breakRightTrack", 
    "_AvatarInputDebug__captureClosestBase", 
    "_AvatarInputDebug__damageDeviceAmmoBayHealth", 
    "_AvatarInputDebug__damageDeviceEngineHealth", 
    "_AvatarInputDebug__damageDeviceFuelTankHealth", 
    "_AvatarInputDebug__damageDeviceGunHealth", 
    "_AvatarInputDebug__destroySelf", 
    "_AvatarInputDebug__explode", 
    "_AvatarInputDebug__heal", 
    "_AvatarInputDebug__hotReload", 
    "_AvatarInputDebug__killEnemyTeam", 
    "_AvatarInputDebug__killEngine", 
    "_AvatarInputDebug__killTankman", 
    "_AvatarInputDebug__killTurret", 
    "_AvatarInputDebug__logTkillRatings", 
    "_AvatarInputDebug__makeScreenShot", 
    "_AvatarInputDebug__moveVehicle", 
    "_AvatarInputDebug__navigateTo", 
    "_AvatarInputDebug__pickup", 
    "_AvatarInputDebug__pickupRoll", 
    "_AvatarInputDebug__predicate", 
    "_AvatarInputDebug__reloadGun", 
    "_AvatarInputDebug__removeAllMarkers", 
    "_AvatarInputDebug__respawnVehicle", 
    "_AvatarInputDebug__setSignal", 
    "_AvatarInputDebug__startFire", 
    "_AvatarInputDebug__stun", 
    "_AvatarInputDebug__teleportToShotPoint", 
    "_AvatarInputDebug__toggleClientFilters", 
    "_AvatarInputDebug__toggleGuiVisibility", 
    "_AvatarInputDebug__togglePauseAI", 
    "_AvatarInputDebug__togglePiercingDebugPanel", 
    "_AvatarInputDebug__toggleShowServerMarker", 
    "_AvatarInputDebug__toggleTeleport", 
    "_player", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__addAreaMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Controls and Input

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__addVehicleMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Battle Interface and HUD, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__bindAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionName, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__breakLeftTrack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__breakRightTrack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__captureClosestBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__damageDeviceAmmoBayHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__damageDeviceEngineHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__damageDeviceFuelTankHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__damageDeviceGunHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__destroySelf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__explode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__heal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__hotReload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__killEnemyTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__killEngine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__killTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__killTurret

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__logTkillRatings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__makeScreenShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__moveVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__navigateTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__pickup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__pickupRoll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__predicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__reloadGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__removeAllMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Controls and Input

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__respawnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__setSignal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__startFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__stun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__teleportToShotPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__toggleClientFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__toggleGuiVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__togglePauseAI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__togglePiercingDebugPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__toggleShowServerMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__toggleTeleport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug._player

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputDebug.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputDebug"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.AvatarInputHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 88, 
  "attribute_names": [
    "DEFAULT_AIH_WORLD_ID", 
    "_AvatarInputHandler__adjustImpulse", 
    "_AvatarInputHandler__aimOffset", 
    "_AvatarInputHandler__canReceiveServerGunMarker", 
    "_AvatarInputHandler__checkSections", 
    "_AvatarInputHandler__constructComponents", 
    "_AvatarInputHandler__ctrlModeName", 
    "_AvatarInputHandler__identifyVehicleType", 
    "_AvatarInputHandler__isModeSwitchInPrebattlePossible", 
    "_AvatarInputHandler__onArenaStarted", 
    "_AvatarInputHandler__onRecreateDevice", 
    "_AvatarInputHandler__onSettingsChanged", 
    "_AvatarInputHandler__onVehicleMatrixBindingChanged", 
    "_AvatarInputHandler__setInitialControlMode", 
    "_AvatarInputHandler__setupCtrls", 
    "_DYNAMIC_CAMERAS_ENABLED_KEY", 
    "_readCfg", 
    "activatePostmortem", 
    "appLoader", 
    "ctrl", 
    "ctrlModeName", 
    "ctrls", 
    "deactivatePostmortem", 
    "dualGunControl", 
    "enableDynamicCamera", 
    "enableHullLock", 
    "getAimingMode", 
    "getAutorotation", 
    "getDeathReason", 
    "getDesiredShotPoint", 
    "getKillerVehicleID", 
    "getMarkerPoint", 
    "getTargeting", 
    "handleAxisEvent", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isATSPG", 
    "isAllowToSwitchPositionOrFPV", 
    "isCameraDynamic", 
    "isControlModeChangeAllowed", 
    "isDetached", 
    "isDualGun", 
    "isFlashBangAllowed", 
    "isGuiVisible", 
    "isHullLockEnabled", 
    "isMagneticAimEnabled", 
    "isObserverFPV", 
    "isSPG", 
    "isSniperStabilized", 
    "isStarted", 
    "isToControlModeSwitchEnabled", 
    "isTwinGun", 
    "movingToRespawnBase", 
    "notifyCameraChanged", 
    "onControlModeChanged", 
    "onExplosionImpulse", 
    "onMinimapClicked", 
    "onObserverControlModeChanged", 
    "onProjectileHit", 
    "onSpecificImpulse", 
    "onVehicleCollision", 
    "onVehicleDeath", 
    "onVehicleShaken", 
    "prerequisites", 
    "reloadDynamicSettings", 
    "remoteCameraSender", 
    "selectPlayer", 
    "setAimingMode", 
    "setAutorotation", 
    "setForcedGuiControlMode", 
    "setGUIVisible", 
    "setKillerVehicleID", 
    "setObservedVehicle", 
    "settingsCore", 
    "showClientGunMarkers", 
    "showServerGunMarker", 
    "siegeModeControl", 
    "siegeModeNotifier", 
    "start", 
    "stop", 
    "switchAutorotation", 
    "updateClientGunMarker", 
    "updateDualAccGunMarker", 
    "updateServerGunMarker", 
    "updateShootingStatus"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer", 
    "components_base.component_controller.ComponentController"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__adjustImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, impulseDir, impulseValue, camera, impulsePosition, vehicleSensitivity, impulseReason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__checkSections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Resources and Configuration

### AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__constructComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

### AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__identifyVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Vehicles

### AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__onArenaStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Resources and Configuration

### AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStatic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Vehicles

### AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__setInitialControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__setupCtrls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler._readCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.activatePostmortem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.ctrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.ctrlModeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.ctrls

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.deactivatePostmortem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.enableDynamicCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.enableHullLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.getAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.AvatarInputHandler.getAutorotation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.getDeathReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.getKillerVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.getMarkerPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Controls and Input

### AvatarInputHandler.AvatarInputHandler.getTargeting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.handleAxisEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Controls and Input

### AvatarInputHandler.AvatarInputHandler.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers, Controls and Input, Equipment and Consumables

### AvatarInputHandler.AvatarInputHandler.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers, Controls and Input, Equipment and Consumables

### AvatarInputHandler.AvatarInputHandler.isATSPG

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.isAllowToSwitchPositionOrFPV

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.isCameraDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.isControlModeChangeAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.isDetached

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.isDualGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.isFlashBangAllowed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

### AvatarInputHandler.AvatarInputHandler.isGuiVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.isHullLockEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.isMagneticAimEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.isObserverFPV

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables, Controls and Input

### AvatarInputHandler.AvatarInputHandler.isSPG

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.isSniperStabilized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.isToControlModeSwitchEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.isTwinGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.notifyCameraChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers, Camera and View, Equipment and Consumables, Controls and Input

### AvatarInputHandler.AvatarInputHandler.onControlModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.onExplosionImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, impulseValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worldPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Controls and Input

### AvatarInputHandler.AvatarInputHandler.onObserverControlModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### AvatarInputHandler.AvatarInputHandler.onProjectileHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, caliber, sensitivity, isOwnShot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.onSpecificImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.onVehicleCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, impactVelocity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Vehicles

### AvatarInputHandler.AvatarInputHandler.onVehicleDeath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, exploded)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Vehicles

### AvatarInputHandler.AvatarInputHandler.onVehicleShaken

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Vehicles

### AvatarInputHandler.AvatarInputHandler.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.reloadDynamicSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Resources and Configuration

### AvatarInputHandler.AvatarInputHandler.remoteCameraSender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.AvatarInputHandler.selectPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.setAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.AvatarInputHandler.setAutorotation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.setForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.setGUIVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.setKillerVehicleID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.setObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Vehicles

### AvatarInputHandler.AvatarInputHandler.showClientGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isShown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.AvatarInputHandler.showServerGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isShown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.AvatarInputHandler.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.switchAutorotation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AvatarInputHandler.updateClientGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.AvatarInputHandler.updateDualAccGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.AvatarInputHandler.updateServerGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.AvatarInputHandler.updateShootingStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, canShoot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.CallbackDelayer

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

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables, Controls and Input

### AvatarInputHandler.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables, Controls and Input

### AvatarInputHandler.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables, Controls and Input

### AvatarInputHandler.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables, Controls and Input

### AvatarInputHandler.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Damage and Destruction, Equipment and Consumables

### AvatarInputHandler.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables, Controls and Input

### AvatarInputHandler.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables, Controls and Input

### AvatarInputHandler.ComponentController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "activate", 
    "addComponent", 
    "deactivate", 
    "destroy", 
    "registerComponent", 
    "removeComponent", 
    "reset", 
    "touchDescriptor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.ComponentController.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ComponentController"
}

### AvatarInputHandler.ComponentController.addComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ComponentController"
}

### AvatarInputHandler.ComponentController.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ComponentController"
}

### AvatarInputHandler.ComponentController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ComponentController"
}

### AvatarInputHandler.ComponentController.registerComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ComponentController"
}

### AvatarInputHandler.ComponentController.removeComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ComponentController"
}

### AvatarInputHandler.ComponentController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ComponentController"
}

### AvatarInputHandler.ComponentController.touchDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptorName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ComponentController"
}

### AvatarInputHandler.ComponentDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ComponentDescriptor__isIterable", 
    "_ComponentDescriptor__setValue"
  ], 
  "bases": [
    "components_base.auto_properties.AutoProperty"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

### AvatarInputHandler.ComponentDescriptor._ComponentDescriptor__isIterable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ComponentDescriptor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

### AvatarInputHandler.ComponentDescriptor._ComponentDescriptor__setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, instance, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ComponentDescriptor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

### AvatarInputHandler.DualGunController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "cancelShootKeyEvent", 
    "handleKeyEvent", 
    "isShotLocked", 
    "updateChargeState"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DualGunController.cancelShootKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DualGunController"
}

**Additional Topics:** Events and Handlers, Controls and Input, Equipment and Consumables

### AvatarInputHandler.DualGunController.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DualGunController"
}

**Additional Topics:** Events and Handlers, Controls and Input, Equipment and Consumables

### AvatarInputHandler.DualGunController.isShotLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DualGunController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DualGunController.updateChargeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DualGunController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameraSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_DynamicCameraSettings__readRange", 
    "getGunImpulse", 
    "getSensitivityToImpulse", 
    "settings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameraSettings._DynamicCameraSettings__readRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameraSettings"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameraSettings.getGunImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, caliber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameraSettings"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameraSettings.getSensitivityToImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleMass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameraSettings"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameraSettings.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameraSettings"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.Event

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

**Additional Topics:** Events and Handlers, Equipment and Consumables, Controls and Input

### AvatarInputHandler.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.Event"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Controls and Input

### AvatarInputHandler.FLRandomReserves

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_FLRandomReserves__FIRST_RESERVE_INDEX", 
    "_FLRandomReserves__SECOND_RESERVE_INDEX", 
    "_FLRandomReserves__guiSessionProvider", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.FLRandomReserves.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.FLRandomReserves"
}

**Additional Topics:** Events and Handlers, Controls and Input, Equipment and Consumables

### AvatarInputHandler.GUI_CTRL_MODE_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "AIMING_ENABLED", 
    "CURSOR_ATTACHED", 
    "CURSOR_DETACHED", 
    "CURSOR_VISIBLE", 
    "GUI_ENABLED", 
    "MOVING_DISABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.GUI_SETTINGS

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Resources and Configuration

### AvatarInputHandler.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### AvatarInputHandler.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.INPUT_HANDLER_CFG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/avatar_input_handler.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.ISettingsCore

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Resources and Configuration

### AvatarInputHandler.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Resources and Configuration

### AvatarInputHandler.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Resources and Configuration

### AvatarInputHandler.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Resources and Configuration

### AvatarInputHandler.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Resources and Configuration

### AvatarInputHandler.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Resources and Configuration

### AvatarInputHandler.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Resources and Configuration

### AvatarInputHandler.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Resources and Configuration

### AvatarInputHandler.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Resources and Configuration

### AvatarInputHandler.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Resources and Configuration

### AvatarInputHandler.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Resources and Configuration

### AvatarInputHandler.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Resources and Configuration

### AvatarInputHandler.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Resources and Configuration

### AvatarInputHandler.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Resources and Configuration

### AvatarInputHandler.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Resources and Configuration

### AvatarInputHandler.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Resources and Configuration

### AvatarInputHandler.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

### AvatarInputHandler.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Resources and Configuration

### AvatarInputHandler.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Resources and Configuration

### AvatarInputHandler.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Resources and Configuration

### AvatarInputHandler.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Resources and Configuration

### AvatarInputHandler.InputLayer

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  AVATAR_INPUT_LAYER

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AVATAR_INPUT_LAYER", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.InputLayer.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

(self: handle) -> str

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.InputLayer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.PrebattleHighlightsCommandsSetup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "guiSessionProvider", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.PrebattleHighlightsCommandsSetup.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PrebattleHighlightsCommandsSetup"
}

**Additional Topics:** Events and Handlers, Controls and Input, Battle Logic, Equipment and Consumables

### AvatarInputHandler.PrebattleSetupsControl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.PrebattleSetupsControl.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PrebattleSetupsControl"
}

**Additional Topics:** Events and Handlers, Controls and Input, Battle Logic, Equipment and Consumables

### AvatarInputHandler.RadarControl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_RadarControl__guiSessionProvider", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.RadarControl.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RadarControl"
}

**Additional Topics:** Events and Handlers, Controls and Input, Equipment and Consumables

### AvatarInputHandler.RemoteCameraSender

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_RemoteCameraSender__sendCameraData", 
    "destroy"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RemoteCameraSender._RemoteCameraSender__sendCameraData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RemoteCameraSender"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RemoteCameraSender.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RemoteCameraSender"
}

**Additional Topics:** Camera and View, Client-Server Communication, Damage and Destruction, Equipment and Consumables

### AvatarInputHandler.SiegeModeControl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_SiegeModeControl__CANT_SWITCH_ERRORS", 
    "_SiegeModeControl__onSiegeStateChanged", 
    "_SiegeModeControl__sessionProvider", 
    "_SiegeModeControl__switchSiegeMode", 
    "destroy", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.SiegeModeControl._SiegeModeControl__onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SiegeModeControl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.SiegeModeControl._SiegeModeControl__switchSiegeMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SiegeModeControl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.SiegeModeControl.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SiegeModeControl"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.SiegeModeControl.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SiegeModeControl"
}

**Additional Topics:** Events and Handlers, Controls and Input, Battle Modes and Scenarios, Equipment and Consumables

### AvatarInputHandler.SiegeModeNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_getSoundNotifications", 
    "construct", 
    "destroy", 
    "notifySiegeModeChanged", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.SiegeModeNotifier._getSoundNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (typeDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SiegeModeNotifier"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.SiegeModeNotifier.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SiegeModeNotifier"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.SiegeModeNotifier.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SiegeModeNotifier"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.SiegeModeNotifier.notifySiegeModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SiegeModeNotifier"
}

**Additional Topics:** Events and Handlers, Battle Modes and Scenarios, Equipment and Consumables, Controls and Input

### AvatarInputHandler.SiegeModeNotifier.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SiegeModeNotifier"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.SiegeModeNotifier.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SiegeModeNotifier"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.SniperAimingSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "destroy", 
    "disable", 
    "enable", 
    "enableAutoRotation", 
    "enableHorizontalStabilizerRuntime", 
    "focusOnPos", 
    "forceFullStabilization", 
    "getDesiredShotPoint", 
    "getHullLockSetting", 
    "getShotPoint", 
    "getStabilizerSettings", 
    "getZoom", 
    "gunPitch", 
    "handleMovement", 
    "hullLockSetting", 
    "onSiegeStateChanged", 
    "overrideZoom", 
    "resetIdealDirection", 
    "setHullLockSetting", 
    "setStabilizerSettings", 
    "turretYaw", 
    "update"
  ], 
  "bases": [
    "BigWorld.IAimingSystem"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.SniperAimingSystem.destroy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

destroy(self: BigWorld.SniperAimingSystem) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Damage and Destruction, Equipment and Consumables

### AvatarInputHandler.SniperAimingSystem.disable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

disable(self: BigWorld.SniperAimingSystem) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.SniperAimingSystem.enable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

enable(self: BigWorld.SniperAimingSystem, target: Vector3, cb: BW::ScriptObject = None) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.SniperAimingSystem.enableAutoRotation

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

enableAutoRotation(self: BigWorld.SniperAimingSystem, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.SniperAimingSystem.enableHorizontalStabilizerRuntime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

enableHorizontalStabilizerRuntime(self: BigWorld.SniperAimingSystem, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.SniperAimingSystem.focusOnPos

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

focusOnPos(self: BigWorld.SniperAimingSystem, arg0: Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.SniperAimingSystem.forceFullStabilization

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

forceFullStabilization(self: BigWorld.SniperAimingSystem, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.SniperAimingSystem.getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getDesiredShotPoint(self: BigWorld.SniperAimingSystem) -> Optional[Vector3]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.SniperAimingSystem.getHullLockSetting

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getHullLockSetting() -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.SniperAimingSystem.getShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getShotPoint(self: BigWorld.SniperAimingSystem) -> Optional[Vector3]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.SniperAimingSystem.getStabilizerSettings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getStabilizerSettings() -> Tuple[bool, bool]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.SniperAimingSystem.getZoom

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getZoom(self: BigWorld.SniperAimingSystem) -> Optional[float]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy

### AvatarInputHandler.SniperAimingSystem.gunPitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.SniperAimingSystem.handleMovement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

handleMovement(self: BigWorld.SniperAimingSystem, arg0: float, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.SniperAimingSystem.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

onSiegeStateChanged(self: BigWorld.SniperAimingSystem, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.SniperAimingSystem.overrideZoom

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

overrideZoom(self: BigWorld.SniperAimingSystem, arg0: float) -> Optional[float]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy

### AvatarInputHandler.SniperAimingSystem.resetIdealDirection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

resetIdealDirection(self: BigWorld.SniperAimingSystem) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.SniperAimingSystem.setHullLockSetting

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setHullLockSetting(arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.SniperAimingSystem.setStabilizerSettings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setStabilizerSettings(arg0: bool, arg1: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.SniperAimingSystem.turretYaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.SniperAimingSystem.update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

update(self: BigWorld.SniperAimingSystem, arg0: float) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.TRIGGER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "AIM", 
    "AIM_AT_VEHICLE", 
    "AREA", 
    "AUTO_AIM_AT_VEHICLE", 
    "CTRL_MODE_CHANGE", 
    "CURRENT_VEHICLE_AREA", 
    "PLAYER_CONTINUOUS_BURST_START", 
    "PLAYER_CONTINUOUS_BURST_STOP", 
    "PLAYER_DETECT_ENEMY", 
    "PLAYER_DEVICE_CRITICAL", 
    "PLAYER_DISCRETE_SHOOT", 
    "PLAYER_ENTER_SPG_SNIPER_MODE", 
    "PLAYER_ENTER_SPG_STRATEGIC_MODE", 
    "PLAYER_LEAVE_SPG_MODE", 
    "PLAYER_MOVE", 
    "PLAYER_RECEIVE_DAMAGE", 
    "PLAYER_SHOT_HIT", 
    "PLAYER_SHOT_MISSED", 
    "PLAYER_TANKMAN_SHOOTED", 
    "PLAYER_USED_AOE_EQUIPMENT", 
    "PLAYER_VEHICLE_IN_FIRE", 
    "PLAYER_VEHICLE_OBSERVED", 
    "PLAYER_VEHICLE_ON_SOFT_TERRAIN", 
    "PLAYER_VEHICLE_TRACKS_DAMAGED", 
    "SHOW_TRACER", 
    "SIXTH_SENSE", 
    "SNIPER_MODE", 
    "STUN", 
    "VEHICLE_DESTROYED", 
    "VEHICLE_VISUAL_VISIBILITY_CHANGED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VehicleMechanicKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Vehicles

### AvatarInputHandler.VehicleUpdateControl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_VehicleUpdateControl__guiSessionProvider", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Vehicles

### AvatarInputHandler.VehicleUpdateControl.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VehicleUpdateControl"
}

**Additional Topics:** Events and Handlers, Controls and Input, Equipment and Consumables, Vehicles

### AvatarInputHandler.VehicleUpgradePanelControl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_VehicleUpgradePanelControl__guiSessionProvider", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

### AvatarInputHandler.VehicleUpgradePanelControl.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VehicleUpgradePanelControl"
}

**Additional Topics:** Events and Handlers, Controls and Input, Equipment and Consumables, User Interface

### AvatarInputHandler.VehiclesSelectionControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_VehiclesSelectionControlMode__dynamicObjectsCache", 
    "_VehiclesSelectionControlMode__guiSessionProvider", 
    "_VehiclesSelectionControlMode__onArenaPeriodChanged", 
    "_VehiclesSelectionControlMode__onLockedState", 
    "_VehiclesSelectionControlMode__updateArenaPeriod", 
    "alwaysReceiveKeyEvents", 
    "camera", 
    "destroy", 
    "disable", 
    "enable", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "moveCameraToDefault", 
    "onRecreateDevice"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VehiclesSelectionControlMode._VehiclesSelectionControlMode__onArenaPeriodChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, periodEndTime, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VehiclesSelectionControlMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VehiclesSelectionControlMode._VehiclesSelectionControlMode__onLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VehiclesSelectionControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VehiclesSelectionControlMode._VehiclesSelectionControlMode__updateArenaPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, periodEndTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VehiclesSelectionControlMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VehiclesSelectionControlMode.alwaysReceiveKeyEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VehiclesSelectionControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Battle Modes and Scenarios, Equipment and Consumables

### AvatarInputHandler.VehiclesSelectionControlMode.camera

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VehiclesSelectionControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VehiclesSelectionControlMode.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VehiclesSelectionControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VehiclesSelectionControlMode.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VehiclesSelectionControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VehiclesSelectionControlMode.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VehiclesSelectionControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VehiclesSelectionControlMode.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VehiclesSelectionControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Battle Modes and Scenarios, Equipment and Consumables

### AvatarInputHandler.VehiclesSelectionControlMode.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VehiclesSelectionControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Battle Modes and Scenarios, Equipment and Consumables

### AvatarInputHandler.VehiclesSelectionControlMode.moveCameraToDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VehiclesSelectionControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VehiclesSelectionControlMode.onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VehiclesSelectionControlMode"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Events and Handlers, Controls and Input

### AvatarInputHandler._ARTY_CTRL_TYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler._BINDING_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AIM_OFFSET", 
    "CLIENT_GUN_MARKER_DATA_PROVIDER", 
    "CLIENT_GUN_MARKER_STATE", 
    "CLIENT_SPG_GUN_MARKER_DATA_PROVIDER", 
    "CTRL_MODE_NAME", 
    "DUAL_ACC_GUN_MARKER_DATA_PROVIDER", 
    "DUAL_ACC_GUN_MARKER_STATE", 
    "GUN_MARKERS_FLAGS", 
    "MULTI_GUN_COLLISIONS", 
    "RANGE", 
    "SERVER_GUN_MARKER_DATA_PROVIDER", 
    "SERVER_GUN_MARKER_STATE", 
    "SERVER_SPG_GUN_MARKER_DATA_PROVIDER", 
    "SPG_SHOTS_INDICATOR_STATE", 
    "STRATEGIC_CAMERA", 
    "ZOOM_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler._CONTROL_MODE_SWITCH_COOLDOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler._CTRLS_FIRST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

arcade

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler._CTRL_MODE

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler._CTRL_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEVELOPMENT", 
    "OPTIONAL", 
    "USUAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler._GUN_MARKER_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ARTY_HIT_ENABLED", 
    "CLIENT_MODE_ENABLED", 
    "CONTROL_ENABLED", 
    "SERVER_MODE_ENABLED", 
    "UNDEFINED", 
    "VIDEO_MODE_ENABLED"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler._GUN_MARKER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CLIENT", 
    "DUAL_ACC", 
    "SERVER", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler._ShakeReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "HIT", 
    "HIT_NO_DAMAGE", 
    "OWN_SHOT", 
    "OWN_SHOT_DELAYED", 
    "SPLASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler._Targeting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "detach", 
    "enable", 
    "getTargetEntity", 
    "isEnabled", 
    "onRecreateDevice"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler._Targeting.detach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler._Targeting"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler._Targeting.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler._Targeting"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler._Targeting.getTargetEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler._Targeting"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler._Targeting.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler._Targeting"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler._Targeting.onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler._Targeting"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler._VertScreenshotCamera

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "destroy", 
    "enable", 
    "isEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler._VertScreenshotCamera.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler._VertScreenshotCamera"
}

**Additional Topics:** Camera and View, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler._VertScreenshotCamera.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doEnable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler._VertScreenshotCamera"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler._VertScreenshotCamera.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler._VertScreenshotCamera"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler._logger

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.addEmptyIfNotExits

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.collectPrebattleCtrlMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.createDevCommandsControl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.createMechanicControls

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.disableShotPointCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (f)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.hasVehicleDescrMechanic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.royaleBonusCap

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

35

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

### AvatarInputHandler.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

## Relationships

- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.PostmortemDelay (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameraSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameraSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameraSettings._DynamicCameraSettings__readRange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameraSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameraSettings.getGunImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameraSettings - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameraSettings.settings (Runtime property descriptor)
- AvatarInputHandler.DynamicCameraSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameraSettings.getSensitivityToImpulse (Runtime class dictionary)
- AvatarInputHandler.ComponentController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.ComponentController - **DECLARES_METHOD** -> AvatarInputHandler.ComponentController.reset (Runtime class dictionary)
- AvatarInputHandler.ComponentController - **DECLARES_METHOD** -> AvatarInputHandler.ComponentController.activate (Runtime class dictionary)
- AvatarInputHandler.ComponentController - **DECLARES_METHOD** -> AvatarInputHandler.ComponentController.addComponent (Runtime class dictionary)
- AvatarInputHandler.ComponentController - **DECLARES_METHOD** -> AvatarInputHandler.ComponentController.deactivate (Runtime class dictionary)
- AvatarInputHandler.ComponentController - **DECLARES_METHOD** -> AvatarInputHandler.ComponentController.registerComponent (Runtime class dictionary)
- AvatarInputHandler.ComponentController - **DECLARES_METHOD** -> AvatarInputHandler.ComponentController.removeComponent (Runtime class dictionary)
- AvatarInputHandler.ComponentController - **DECLARES_METHOD** -> AvatarInputHandler.ComponentController.destroy (Runtime class dictionary)
- AvatarInputHandler.ComponentController - **DECLARES_METHOD** -> AvatarInputHandler.ComponentController.touchDescriptor (Runtime class dictionary)
- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.DynamicCameras.StrategicCamera (Runtime module namespace reference)
- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.DynamicCameras (Runtime module namespace reference)
- AvatarInputHandler - **IMPORTS** -> functools (Runtime module namespace reference)
- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.RespawnDeathMode (Runtime module namespace reference)
- AvatarInputHandler._Targeting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler._Targeting - **DECLARES_METHOD** -> AvatarInputHandler._Targeting.getTargetEntity (Runtime class dictionary)
- AvatarInputHandler._Targeting - **DECLARES_METHOD** -> AvatarInputHandler._Targeting.enable (Runtime class dictionary)
- AvatarInputHandler._Targeting - **DECLARES_METHOD** -> AvatarInputHandler._Targeting.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler._Targeting - **DECLARES_METHOD** -> AvatarInputHandler._Targeting.isEnabled (Runtime class dictionary)
- AvatarInputHandler._Targeting - **DECLARES_METHOD** -> AvatarInputHandler._Targeting.detach (Runtime class dictionary)
- AvatarInputHandler.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> AvatarInputHandler.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- AvatarInputHandler.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> AvatarInputHandler.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- AvatarInputHandler.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> AvatarInputHandler.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- AvatarInputHandler.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> AvatarInputHandler.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- AvatarInputHandler.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> AvatarInputHandler.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- AvatarInputHandler._CTRL_MODE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.keys_handlers (Runtime module namespace reference)
- AvatarInputHandler._VertScreenshotCamera - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler._VertScreenshotCamera - **DECLARES_METHOD** -> AvatarInputHandler._VertScreenshotCamera.enable (Runtime class dictionary)
- AvatarInputHandler._VertScreenshotCamera - **DECLARES_METHOD** -> AvatarInputHandler._VertScreenshotCamera.destroy (Runtime class dictionary)
- AvatarInputHandler._VertScreenshotCamera - **DECLARES_PROPERTY** -> AvatarInputHandler._VertScreenshotCamera.isEnabled (Runtime property descriptor)
- AvatarInputHandler - **IMPORTS** -> Math (Runtime module namespace reference)
- AvatarInputHandler.GUI_CTRL_MODE_FLAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler - **IMPORTS** -> Keys (Runtime module namespace reference)
- AvatarInputHandler.TRIGGER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.vehicles_selection_mode (Runtime module namespace reference)
- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.MapCaseMode (Runtime module namespace reference)
- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.kill_cam_mode_helpers (Runtime module namespace reference)
- AvatarInputHandler.RadarControl - **INHERITS** -> AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.RadarControl - **DECLARES_METHOD** -> AvatarInputHandler.RadarControl.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.SiegeModeControl - **INHERITS** -> AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.SiegeModeControl - **DECLARES_METHOD** -> AvatarInputHandler.SiegeModeControl.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.SiegeModeControl - **DECLARES_METHOD** -> AvatarInputHandler.SiegeModeControl._SiegeModeControl__onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.SiegeModeControl - **DECLARES_METHOD** -> AvatarInputHandler.SiegeModeControl._SiegeModeControl__switchSiegeMode (Runtime class dictionary)
- AvatarInputHandler.SiegeModeControl - **DECLARES_METHOD** -> AvatarInputHandler.SiegeModeControl.destroy (Runtime class dictionary)
- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.DynamicCameras.SniperCamera (Runtime module namespace reference)
- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.gun_marker_ctrl (Runtime module namespace reference)
- AvatarInputHandler.RemoteCameraSender - **INHERITS** -> AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.RemoteCameraSender - **DECLARES_METHOD** -> AvatarInputHandler.RemoteCameraSender.destroy (Runtime class dictionary)
- AvatarInputHandler.RemoteCameraSender - **DECLARES_METHOD** -> AvatarInputHandler.RemoteCameraSender._RemoteCameraSender__sendCameraData (Runtime class dictionary)
- AvatarInputHandler.VehicleUpgradePanelControl - **INHERITS** -> AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.VehicleUpgradePanelControl - **DECLARES_METHOD** -> AvatarInputHandler.VehicleUpgradePanelControl.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.AimingSystems (Runtime module namespace reference)
- AvatarInputHandler.ComponentDescriptor - **INHERITS** -> components_base.auto_properties.AutoProperty (Runtime class __bases__)
- AvatarInputHandler.ComponentDescriptor - **DECLARES_METHOD** -> AvatarInputHandler.ComponentDescriptor._ComponentDescriptor__isIterable (Runtime class dictionary)
- AvatarInputHandler.ComponentDescriptor - **DECLARES_METHOD** -> AvatarInputHandler.ComponentDescriptor._ComponentDescriptor__setValue (Runtime class dictionary)
- AvatarInputHandler - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.DynamicCameras.DualGunCamera (Runtime module namespace reference)
- AvatarInputHandler - **IMPORTS** -> aih_constants (Runtime module namespace reference)
- AvatarInputHandler.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.CallbackDelayer.delayCallback (Runtime class dictionary)
- AvatarInputHandler.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- AvatarInputHandler.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- AvatarInputHandler.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.CallbackDelayer.destroy (Runtime class dictionary)
- AvatarInputHandler.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.CallbackDelayer.stopCallback (Runtime class dictionary)
- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.kill_cam_modes (Runtime module namespace reference)
- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.StrategicCamerasInterpolator (Runtime module namespace reference)
- AvatarInputHandler.AvatarInputDebug - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__breakRightTrack (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__startFire (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__explode (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__damageDeviceGunHealth (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__teleportToShotPoint (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__pickup (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__destroySelf (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__damageDeviceFuelTankHealth (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__toggleShowServerMarker (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__damageDeviceEngineHealth (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__moveVehicle (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__killEngine (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__captureClosestBase (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__respawnVehicle (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__bindAction (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__togglePiercingDebugPanel (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_PROPERTY** -> AvatarInputHandler.AvatarInputDebug._player (Runtime property descriptor)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__hotReload (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug.start (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__addAreaMarker (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__killEnemyTeam (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__logTkillRatings (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__breakLeftTrack (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__killTankman (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__removeAllMarkers (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug.stop (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__stun (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__toggleClientFilters (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__killTurret (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__damageDeviceAmmoBayHealth (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__pickupRoll (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__setSignal (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__makeScreenShot (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__addVehicleMarker (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__toggleGuiVisibility (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__navigateTo (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__reloadGun (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__predicate (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__toggleTeleport (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__togglePauseAI (Runtime class dictionary)
- AvatarInputHandler.AvatarInputDebug - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputDebug._AvatarInputDebug__heal (Runtime class dictionary)
- AvatarInputHandler - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- AvatarInputHandler.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.ISettingsCore.clearStorages (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.ISettingsCore.isReady (Runtime property descriptor)
- AvatarInputHandler.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.ISettingsCore.revertSettings (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.ISettingsCore.applySetting (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.ISettingsCore.fini (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.ISettingsCore.applyStorages (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.ISettingsCore.interfaceScale (Runtime property descriptor)
- AvatarInputHandler.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.ISettingsCore.packSettings (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.ISettingsCore.isSettingChanged (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.ISettingsCore.clear (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.ISettingsCore.serverSettings (Runtime property descriptor)
- AvatarInputHandler.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.ISettingsCore.init (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.ISettingsCore.previewSetting (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.ISettingsCore.getSetting (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.ISettingsCore.getApplyMethod (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.ISettingsCore.storages (Runtime property descriptor)
- AvatarInputHandler.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.ISettingsCore.options (Runtime property descriptor)
- AvatarInputHandler.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.ISettingsCore.applySettings (Runtime class dictionary)
- AvatarInputHandler.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.ISettingsCore.confirmChanges (Runtime class dictionary)
- AvatarInputHandler - **IMPORTS** -> gui.app_loader.settings (Runtime module namespace reference)
- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.remote_camera_sender (Runtime module namespace reference)
- AvatarInputHandler - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- AvatarInputHandler - **IMPORTS** -> TriggersManager (Runtime module namespace reference)
- AvatarInputHandler - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- AvatarInputHandler._ShakeReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.SiegeModeNotifier - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.SiegeModeNotifier - **DECLARES_METHOD** -> AvatarInputHandler.SiegeModeNotifier.notifySiegeModeChanged (Runtime class dictionary)
- AvatarInputHandler.SiegeModeNotifier - **DECLARES_METHOD** -> AvatarInputHandler.SiegeModeNotifier._getSoundNotifications (Runtime class dictionary)
- AvatarInputHandler.SiegeModeNotifier - **DECLARES_METHOD** -> AvatarInputHandler.SiegeModeNotifier.stop (Runtime class dictionary)
- AvatarInputHandler.SiegeModeNotifier - **DECLARES_METHOD** -> AvatarInputHandler.SiegeModeNotifier.construct (Runtime class dictionary)
- AvatarInputHandler.SiegeModeNotifier - **DECLARES_METHOD** -> AvatarInputHandler.SiegeModeNotifier.start (Runtime class dictionary)
- AvatarInputHandler.SiegeModeNotifier - **DECLARES_METHOD** -> AvatarInputHandler.SiegeModeNotifier.destroy (Runtime class dictionary)
- AvatarInputHandler.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- AvatarInputHandler.Event - **DECLARES_METHOD** -> AvatarInputHandler.Event.clear (Runtime class dictionary)
- AvatarInputHandler - **IMPORTS** -> CGF (Runtime module namespace reference)
- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.DynamicCameras.twin_gun_camera (Runtime module namespace reference)
- AvatarInputHandler - **IMPORTS** -> gui.battle_control.event_dispatcher (Runtime module namespace reference)
- AvatarInputHandler.AvatarInputHandler - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.AvatarInputHandler - **INHERITS** -> components_base.component_controller.ComponentController (Runtime class __bases__)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.getMarkerPoint (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.handleAxisEvent (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.setKillerVehicleID (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.onVehicleDeath (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.isHullLockEnabled (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__setInitialControlMode (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.notifyCameraChanged (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.selectPlayer (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.getAutorotation (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__setupCtrls (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.start (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_PROPERTY** -> AvatarInputHandler.AvatarInputHandler.isMagneticAimEnabled (Runtime property descriptor)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_PROPERTY** -> AvatarInputHandler.AvatarInputHandler.isStarted (Runtime property descriptor)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.showServerGunMarker (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.enableDynamicCamera (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.activatePostmortem (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.isControlModeChangeAllowed (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.isAllowToSwitchPositionOrFPV (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_PROPERTY** -> AvatarInputHandler.AvatarInputHandler.ctrls (Runtime property descriptor)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.onSpecificImpulse (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.getKillerVehicleID (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.updateDualAccGunMarker (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.stop (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.updateClientGunMarker (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__onSettingsChanged (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.getTargeting (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.isCameraDynamic (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__checkSections (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.onVehicleCollision (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.isSniperStabilized (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.switchAutorotation (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.onProjectileHit (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.setAutorotation (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_PROPERTY** -> AvatarInputHandler.AvatarInputHandler.isTwinGun (Runtime property descriptor)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_PROPERTY** -> AvatarInputHandler.AvatarInputHandler.ctrl (Runtime property descriptor)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.setAimingMode (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.updateServerGunMarker (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.getAimingMode (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.onVehicleShaken (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.enableHullLock (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.reloadDynamicSettings (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_PROPERTY** -> AvatarInputHandler.AvatarInputHandler.isFlashBangAllowed (Runtime property descriptor)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.isToControlModeSwitchEnabled (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_PROPERTY** -> AvatarInputHandler.AvatarInputHandler.isDetached (Runtime property descriptor)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.onControlModeChanged (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler._readCfg (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.setObservedVehicle (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.getDeathReason (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_PROPERTY** -> AvatarInputHandler.AvatarInputHandler.isSPG (Runtime property descriptor)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.onObserverControlModeChanged (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.updateShootingStatus (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.onExplosionImpulse (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_PROPERTY** -> AvatarInputHandler.AvatarInputHandler.remoteCameraSender (Runtime property descriptor)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_PROPERTY** -> AvatarInputHandler.AvatarInputHandler.isObserverFPV (Runtime property descriptor)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_PROPERTY** -> AvatarInputHandler.AvatarInputHandler.isGuiVisible (Runtime property descriptor)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__identifyVehicleType (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.prerequisites (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__adjustImpulse (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.onMinimapClicked (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.showClientGunMarkers (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_PROPERTY** -> AvatarInputHandler.AvatarInputHandler.isATSPG (Runtime property descriptor)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__constructComponents (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler._AvatarInputHandler__onArenaStarted (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_PROPERTY** -> AvatarInputHandler.AvatarInputHandler.ctrlModeName (Runtime property descriptor)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_METHOD** -> AvatarInputHandler.AvatarInputHandler.deactivatePostmortem (Runtime class dictionary)
- AvatarInputHandler.AvatarInputHandler - **DECLARES_PROPERTY** -> AvatarInputHandler.AvatarInputHandler.isDualGun (Runtime property descriptor)
- AvatarInputHandler.PrebattleHighlightsCommandsSetup - **INHERITS** -> AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.PrebattleHighlightsCommandsSetup - **DECLARES_METHOD** -> AvatarInputHandler.PrebattleHighlightsCommandsSetup.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.VehiclesSelectionControlMode - **INHERITS** -> AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- AvatarInputHandler.VehiclesSelectionControlMode - **DECLARES_METHOD** -> AvatarInputHandler.VehiclesSelectionControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.VehiclesSelectionControlMode - **DECLARES_METHOD** -> AvatarInputHandler.VehiclesSelectionControlMode._VehiclesSelectionControlMode__onArenaPeriodChanged (Runtime class dictionary)
- AvatarInputHandler.VehiclesSelectionControlMode - **DECLARES_METHOD** -> AvatarInputHandler.VehiclesSelectionControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.VehiclesSelectionControlMode - **DECLARES_METHOD** -> AvatarInputHandler.VehiclesSelectionControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.VehiclesSelectionControlMode - **DECLARES_METHOD** -> AvatarInputHandler.VehiclesSelectionControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- AvatarInputHandler.VehiclesSelectionControlMode - **DECLARES_METHOD** -> AvatarInputHandler.VehiclesSelectionControlMode._VehiclesSelectionControlMode__updateArenaPeriod (Runtime class dictionary)
- AvatarInputHandler.VehiclesSelectionControlMode - **DECLARES_METHOD** -> AvatarInputHandler.VehiclesSelectionControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.VehiclesSelectionControlMode - **DECLARES_METHOD** -> AvatarInputHandler.VehiclesSelectionControlMode.moveCameraToDefault (Runtime class dictionary)
- AvatarInputHandler.VehiclesSelectionControlMode - **DECLARES_METHOD** -> AvatarInputHandler.VehiclesSelectionControlMode._VehiclesSelectionControlMode__onLockedState (Runtime class dictionary)
- AvatarInputHandler.VehiclesSelectionControlMode - **DECLARES_PROPERTY** -> AvatarInputHandler.VehiclesSelectionControlMode.camera (Runtime property descriptor)
- AvatarInputHandler.VehiclesSelectionControlMode - **DECLARES_METHOD** -> AvatarInputHandler.VehiclesSelectionControlMode.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.VehiclesSelectionControlMode - **DECLARES_METHOD** -> AvatarInputHandler.VehiclesSelectionControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.DynamicCameras.ArcadeCamera (Runtime module namespace reference)
- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.DynamicCameras.kill_cam_camera (Runtime module namespace reference)
- AvatarInputHandler.PrebattleSetupsControl - **INHERITS** -> AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.PrebattleSetupsControl - **DECLARES_METHOD** -> AvatarInputHandler.PrebattleSetupsControl.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler._CTRL_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.cameras (Runtime module namespace reference)
- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.player_notifications (Runtime module namespace reference)
- AvatarInputHandler - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.steel_hunter_control_modes (Runtime module namespace reference)
- AvatarInputHandler.ArmorFlashlightControl - **INHERITS** -> AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.ArmorFlashlightControl - **DECLARES_METHOD** -> AvatarInputHandler.ArmorFlashlightControl.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.DynamicCameras.ArtyCamera (Runtime module namespace reference)
- AvatarInputHandler - **IMPORTS** -> Input (Runtime module namespace reference)
- AvatarInputHandler - **IMPORTS** -> math (Runtime module namespace reference)
- AvatarInputHandler._GUN_MARKER_FLAG - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- AvatarInputHandler.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.SniperAimingSystem - **INHERITS** -> BigWorld.IAimingSystem (Runtime class __bases__)
- AvatarInputHandler.SniperAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.SniperAimingSystem.gunPitch (Runtime property descriptor)
- AvatarInputHandler.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.SniperAimingSystem.enable (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.SniperAimingSystem.resetIdealDirection (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.SniperAimingSystem.getHullLockSetting (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.SniperAimingSystem.update (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.SniperAimingSystem.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.SniperAimingSystem.getZoom (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.SniperAimingSystem.handleMovement (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.SniperAimingSystem.overrideZoom (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.SniperAimingSystem.setHullLockSetting (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.SniperAimingSystem.enableHorizontalStabilizerRuntime (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.SniperAimingSystem.enableAutoRotation (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.SniperAimingSystem.getStabilizerSettings (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.SniperAimingSystem.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.SniperAimingSystem.getShotPoint (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.SniperAimingSystem.forceFullStabilization (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.SniperAimingSystem.disable (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.SniperAimingSystem.turretYaw (Runtime property descriptor)
- AvatarInputHandler.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.SniperAimingSystem.destroy (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.SniperAimingSystem.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.SniperAimingSystem.setStabilizerSettings (Runtime class dictionary)
- AvatarInputHandler - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- AvatarInputHandler.DualGunController - **INHERITS** -> AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.DualGunController - **DECLARES_METHOD** -> AvatarInputHandler.DualGunController.updateChargeState (Runtime class dictionary)
- AvatarInputHandler.DualGunController - **DECLARES_PROPERTY** -> AvatarInputHandler.DualGunController.isShotLocked (Runtime property descriptor)
- AvatarInputHandler.DualGunController - **DECLARES_METHOD** -> AvatarInputHandler.DualGunController.cancelShootKeyEvent (Runtime class dictionary)
- AvatarInputHandler.DualGunController - **DECLARES_METHOD** -> AvatarInputHandler.DualGunController.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler - **IMPORTS** -> typing (Runtime module namespace reference)
- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.control_modes (Runtime module namespace reference)
- AvatarInputHandler._BINDING_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler - **IMPORTS** -> constants (Runtime module namespace reference)
- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.VideoCamera (Runtime module namespace reference)
- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.commands (Runtime module namespace reference)
- AvatarInputHandler - **IMPORTS** -> logging (Runtime module namespace reference)
- AvatarInputHandler.InputLayer - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.InputLayer - **DECLARES_PROPERTY** -> AvatarInputHandler.InputLayer.name (Runtime property descriptor)
- AvatarInputHandler.FLRandomReserves - **INHERITS** -> AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.FLRandomReserves - **DECLARES_METHOD** -> AvatarInputHandler.FLRandomReserves.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.VehicleUpdateControl - **INHERITS** -> AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.VehicleUpdateControl - **DECLARES_METHOD** -> AvatarInputHandler.VehicleUpdateControl.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler._GUN_MARKER_TYPE - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- AvatarInputHandler - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.rotating_cursor_camera (Runtime module namespace reference)
- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- AvatarInputHandler.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.IAppLoader - **DECLARES_METHOD** -> AvatarInputHandler.IAppLoader.changeSpace (Runtime class dictionary)
- AvatarInputHandler.IAppLoader - **DECLARES_METHOD** -> AvatarInputHandler.IAppLoader.getWaitingWorker (Runtime class dictionary)
- AvatarInputHandler.IAppLoader - **DECLARES_METHOD** -> AvatarInputHandler.IAppLoader.createBattle (Runtime class dictionary)
- AvatarInputHandler.IAppLoader - **DECLARES_METHOD** -> AvatarInputHandler.IAppLoader.switchAccountEntity (Runtime class dictionary)
- AvatarInputHandler.IAppLoader - **DECLARES_METHOD** -> AvatarInputHandler.IAppLoader.attachCursor (Runtime class dictionary)
- AvatarInputHandler.IAppLoader - **DECLARES_METHOD** -> AvatarInputHandler.IAppLoader.getAppStateID (Runtime class dictionary)
- AvatarInputHandler.IAppLoader - **DECLARES_METHOD** -> AvatarInputHandler.IAppLoader.fini (Runtime class dictionary)
- AvatarInputHandler.IAppLoader - **DECLARES_METHOD** -> AvatarInputHandler.IAppLoader.createLobby (Runtime class dictionary)
- AvatarInputHandler.IAppLoader - **DECLARES_METHOD** -> AvatarInputHandler.IAppLoader.detachCursor (Runtime class dictionary)
- AvatarInputHandler.IAppLoader - **DECLARES_METHOD** -> AvatarInputHandler.IAppLoader.showLobby (Runtime class dictionary)
- AvatarInputHandler.IAppLoader - **DECLARES_METHOD** -> AvatarInputHandler.IAppLoader.getSpaceID (Runtime class dictionary)
- AvatarInputHandler.IAppLoader - **DECLARES_METHOD** -> AvatarInputHandler.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- AvatarInputHandler.IAppLoader - **DECLARES_METHOD** -> AvatarInputHandler.IAppLoader.syncCursor (Runtime class dictionary)
- AvatarInputHandler.IAppLoader - **DECLARES_METHOD** -> AvatarInputHandler.IAppLoader.destroyLobby (Runtime class dictionary)
- AvatarInputHandler.IAppLoader - **DECLARES_METHOD** -> AvatarInputHandler.IAppLoader.getDefBattleApp (Runtime class dictionary)
- AvatarInputHandler.IAppLoader - **DECLARES_METHOD** -> AvatarInputHandler.IAppLoader.init (Runtime class dictionary)
- AvatarInputHandler.IAppLoader - **DECLARES_METHOD** -> AvatarInputHandler.IAppLoader.getApp (Runtime class dictionary)
- AvatarInputHandler.IAppLoader - **DECLARES_METHOD** -> AvatarInputHandler.IAppLoader.handleKey (Runtime class dictionary)
- AvatarInputHandler.IAppLoader - **DECLARES_METHOD** -> AvatarInputHandler.IAppLoader.destroyBattle (Runtime class dictionary)
- AvatarInputHandler - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- AvatarInputHandler - **IMPORTS** -> AvatarInputHandler.spg_marker_helpers (Runtime module namespace reference)