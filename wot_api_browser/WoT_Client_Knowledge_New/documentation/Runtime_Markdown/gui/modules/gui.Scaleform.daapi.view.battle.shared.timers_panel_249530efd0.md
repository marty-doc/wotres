# gui.Scaleform.daapi.view.battle.shared.timers_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.timers_panel
- **Objects:** 302
- **Updated:** 2026-12-02 11:00:54

## Objects

### gui.Scaleform.daapi.view.battle.shared.timers_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 65, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "AvatarInputHandler", 
    "BATTLE_NOTIFICATIONS_TIMER_COLORS", 
    "BATTLE_NOTIFICATIONS_TIMER_LINKAGES", 
    "BattleReplay", 
    "BattleRoyaleEquipments", 
    "BigWorld", 
    "CROSSHAIR_VIEW_ID", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "INGAME_GUI", 
    "MethodsRules", 
    "PythonTimer", 
    "R", 
    "SoundGroups", 
    "TimerComponent", 
    "TimersPanel", 
    "TimersPanelMeta", 
    "VEHICLE_VIEW_STATE", 
    "VehicleMechanicKeys", 
    "_ActionScriptTimer", 
    "_ActionScriptTimerMixin", 
    "_BaseTimersCollection", 
    "_MAX_DISPLAYED_SECONDARY_STATUS_TIMERS", 
    "_ON_VEHICLE_CONTROLLING_UPDATE", 
    "_PythonTimer", 
    "_PythonTimerMixin", 
    "_RegularStackTimersCollection", 
    "_RegularTimersCollection", 
    "_ReplayStackTimersCollection", 
    "_ReplayTimersCollection", 
    "_SECONDARY_TIMERS", 
    "_StackTimersCollection", 
    "_TIMERS_PRIORITY", 
    "_TIMER_STATES", 
    "_TimersCollection", 
    "_VERTICAL_SHIFT_WITH_AUTOLOADER_IN_SNIPER_MODE", 
    "_hideTimerView", 
    "_logger", 
    "_mapping", 
    "_showTimerView", 
    "absolute_import", 
    "almostEqual", 
    "avatar_getter", 
    "backport", 
    "cmp", 
    "defaultdict", 
    "dependency", 
    "g_replayEvents", 
    "gui_event_dispatcher", 
    "hasVehicleDescrMechanic", 
    "isAutoReloadGun", 
    "logging", 
    "math", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "viewvalues", 
    "weakref"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS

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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler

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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__adjustImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, impulseDir, impulseValue, camera, impulsePosition, vehicleSensitivity, impulseReason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__checkSections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__constructComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__identifyVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__onArenaStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStatic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__setInitialControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__setupCtrls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._readCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.activatePostmortem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.ctrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.ctrlModeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.ctrls

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.deactivatePostmortem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.enableDynamicCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.enableHullLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getAutorotation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getDeathReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getKillerVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getMarkerPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getTargeting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.handleAxisEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isATSPG

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isAllowToSwitchPositionOrFPV

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isCameraDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isControlModeChangeAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isDetached

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isDualGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isFlashBangAllowed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isGuiVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isHullLockEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isMagneticAimEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isObserverFPV

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isSPG

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isSniperStabilized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isToControlModeSwitchEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isTwinGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.notifyCameraChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onControlModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onExplosionImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, impulseValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worldPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onObserverControlModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onProjectileHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, caliber, sensitivity, isOwnShot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onSpecificImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onVehicleCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, impactVelocity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onVehicleDeath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, exploded)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onVehicleShaken

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.reloadDynamicSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.remoteCameraSender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.selectPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.setAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.setAutorotation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.setForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.setGUIVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.setKillerVehicleID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.setObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.showClientGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isShown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.showServerGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isShown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.switchAutorotation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.updateClientGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.updateDualAccGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.updateServerGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.updateShootingStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, canShoot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.BATTLE_NOTIFICATIONS_TIMER_COLORS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CUSTOM", 
    "GRAY", 
    "GREEN", 
    "GREEN_DISABLED", 
    "LIGHT_BLUE", 
    "ORANGE", 
    "ORANGE_WARNING", 
    "RED", 
    "WHITE", 
    "YELLOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.BATTLE_NOTIFICATIONS_TIMER_LINKAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 89, 
  "attribute_names": [
    "AIRSTRIKE_ICON", 
    "BATTLE_ROYALE_COUNTER_TIMER_UI", 
    "BATTLE_ROYALE_DESTROY_TIMER_UI", 
    "BATTLE_ROYALE_TIMER_UI", 
    "BERSERKER_ICON", 
    "BLOCKED_ICON", 
    "COMP7_AGGRESSIVE_DETECTION_ICON", 
    "COMP7_ALLY_SUPPORT_ICON", 
    "COMP7_AOE_HEAL_ICON", 
    "COMP7_AOE_INSPIRE_ICON", 
    "COMP7_BERSERK_ICON", 
    "COMP7_CONCENTRATION_ICON", 
    "COMP7_HUNTER_ICON", 
    "COMP7_ILLUMINATION_FLARE_ICON", 
    "COMP7_JUGGERNAUT_ICON", 
    "COMP7_MARCH_ICON", 
    "COMP7_RISKY_ATTACK_HEAL_ICON", 
    "COMP7_RISKY_ATTACK_ICON", 
    "COMP7_SNIPER_ICON", 
    "COMP7_SURE_SHOT_ICON", 
    "CORRODING_SHOT_ICON", 
    "DAMAGING_DEATHZONE_ICON", 
    "DAMAGING_DEATHZONE_ICON_CN", 
    "DAMAGING_SMOKE_ICON", 
    "DANGER_ICON", 
    "DEATHZONE_ICON", 
    "DEATHZONE_ICON_CN", 
    "DESTROY_TIMER_DANGER_ZONE", 
    "DESTROY_TIMER_DANGER_ZONE_SMALL", 
    "DESTROY_TIMER_UI", 
    "DROWN_ICON", 
    "ENEMY_SMOKE_ICON", 
    "EVENTWARNING_ICON", 
    "FIRE_CIRCLE_ICON", 
    "FIRE_ICON", 
    "GAS_DRAFT_ICON", 
    "GRINCH_DANGER_ICON", 
    "GRINCH_DART_STUN_MARK_ICON", 
    "GRINCH_FLARE_MARK_ICON", 
    "GRINCH_INTERRUPTED_HEALING_ICON", 
    "GRINCH_MISSILE_ICON", 
    "GRINCH_WARNING_ICON", 
    "HALF_OVERTURNED_ICON", 
    "HEAL_ICON_FRONTLINE", 
    "HEAL_POINT_ICON", 
    "HP_RESTORE_ON_DAMAGE_ICON", 
    "INSPIRE_ICON", 
    "INSPIRE_SOURCE_ICON", 
    "ORANGE_ZONE_ICON_CONTENT", 
    "OVERTURNED_GREEN_ICON", 
    "OVERTURNED_ICON", 
    "POI_GREEN_ARTILLERY_ICON", 
    "POI_GREEN_ARTILLERY_SMALL_ICON", 
    "POI_GREEN_ILLUMINATION_FLARE_ICON", 
    "POI_GREEN_ILLUMINATION_FLARE_SMALL_ICON", 
    "POI_GREEN_RECON_ICON", 
    "POI_GREEN_RECON_SMALL_ICON", 
    "POI_MAIN_TIMER_UI", 
    "POI_ORANGE_ARTILLERY_ICON", 
    "POI_ORANGE_ARTILLERY_SMALL_ICON", 
    "POI_ORANGE_CROSS_ICON", 
    "POI_ORANGE_CROSS_SMALL_ICON", 
    "POI_ORANGE_ILLUMINATION_FLARE_ICON", 
    "POI_ORANGE_ILLUMINATION_FLARE_SMALL_ICON", 
    "POI_ORANGE_RECON_ICON", 
    "POI_ORANGE_RECON_SMALL_ICON", 
    "POI_SECONDARY_TIMER_UI", 
    "POI_TIMER_UI", 
    "RECOVERY_ICON", 
    "RECOVERY_ICON_CONTENT", 
    "RECOVERY_ZONE_ICON", 
    "RESUPPLY_TIMER_SMALL_UI", 
    "RESUPPLY_TIMER_UI", 
    "SECONDARY_TIMER_UI", 
    "SHIELD_ICON", 
    "SHOT_PASSION_ICON", 
    "SMOKE_ICON", 
    "STATUS_NOTIFICATION_TIMER", 
    "STEALTH_ICON", 
    "STEALTH_INACTIVE_ICON", 
    "STUN_ICON", 
    "TARGET_DESIGNATOR_ICON", 
    "THUNDER_STRIKE_ICON", 
    "UNDER_FIRE_ICON", 
    "WARNING_ICON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.BattleRoyaleEquipments

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AFTER_BURNING", 
    "ARCADE_SMOKE", 
    "BERSERKER", 
    "BOMBER", 
    "CLING_BRANDER", 
    "CORRODING_SHOT", 
    "FIRE_CIRCLE", 
    "HEAL_POINT", 
    "KAMIKAZE", 
    "LARGE_REPAIRKIT", 
    "MINE_FIELD", 
    "REGENERATION_KIT", 
    "REPAIR_POINT", 
    "SELF_BUFF", 
    "SHOT_PASSION", 
    "SMOKE", 
    "SMOKE_WITH_DAMAGE", 
    "THUNDER_STRIKE", 
    "TRAP_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.CROSSHAIR_VIEW_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ARCADE", 
    "POSTMORTEM", 
    "SNIPER", 
    "STRATEGIC", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext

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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1095, 
  "attribute_names": [
    "AIM_ZOOM", 
    "ATTACKREASON_ARTILLERYPROTECTION", 
    "ATTACKREASON_ARTILLERY_SECTOR", 
    "ATTACKREASON_BOMBERS", 
    "BATTLECOMMUNICATION_HINT_DESCRIPTION", 
    "BATTLECOMMUNICATION_HINT_PRESS", 
    "BATTLEENDWARNING_TEXT", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_W2GT_WARNING_GETTINGDATAERROR", 
    "BATTLEMESSENGER_W2GT_WARNING_NODATA", 
    "BATTLEPROGRESS_HINT_DESCRIPTION", 
    "BATTLEPROGRESS_HINT_NOBINDINGKEY", 
    "BATTLEPROGRESS_HINT_PRESS", 
    "BATTLE_NOTIFIER_LOSE", 
    "BATTLE_NOTIFIER_TIE", 
    "BATTLE_NOTIFIER_WIN", 
    "BOT_BOSS", 
    "BOT_ELITE", 
    "BURNOUT_HINT_ENGINEDAMAGED", 
    "BURNOUT_HINT_ENGINEDAMAGEWARNING", 
    "CHAT_EXAMPLE_AFFIRMATIVE", 
    "CHAT_EXAMPLE_ATTACK_ENEMY", 
    "CHAT_EXAMPLE_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_ATK", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_DEF", 
    "CHAT_EXAMPLE_ATTENTION_TO_CELL", 
    "CHAT_EXAMPLE_ATTENTION_TO_POSITION", 
    "CHAT_EXAMPLE_ENUM", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_EAST", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_WEST", 
    "CHAT_EXAMPLE_GOING_THERE", 
    "CHAT_EXAMPLE_HELP_ME", 
    "CHAT_EXAMPLE_HELP_ME_EX", 
    "CHAT_EXAMPLE_NEGATIVE", 
    "CHAT_EXAMPLE_OVERHEATED_GUN", 
    "CHAT_EXAMPLE_POSITIVE", 
    "CHAT_EXAMPLE_RELOADING_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_GUN", 
    "CHAT_EXAMPLE_RELOADING_READY", 
    "CHAT_EXAMPLE_RELOADING_READY_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_UNAVAILABLE", 
    "CHAT_EXAMPLE_SPG_AIM_AREA", 
    "CHAT_EXAMPLE_SUPPORTING_ALLY", 
    "CHAT_EXAMPLE_THANKS", 
    "CHAT_EXAMPLE_TURN_BACK", 
    "CHAT_SHORTCUTS_AFFIRMATIVE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ATTACKING_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_EMPTY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_RELOADING", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_CELL", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION_GRIDINFO", 
    "CHAT_SHORTCUTS_DEFENDING_BASE", 
    "CHAT_SHORTCUTS_DEFENDING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ENUM", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_EAST", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_WEST", 
    "CHAT_SHORTCUTS_GOING_THERE", 
    "CHAT_SHORTCUTS_GOING_THERE_GRIDINFO", 
    "CHAT_SHORTCUTS_HELP_ME", 
    "CHAT_SHORTCUTS_HELP_ME_EX", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_NEGATIVE", 
    "CHAT_SHORTCUTS_OVERHEATED_GUN", 
    "CHAT_SHORTCUTS_POSITIVE", 
    "CHAT_SHORTCUTS_RELOADING_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_GUN", 
    "CHAT_SHORTCUTS_RELOADING_READY", 
    "CHAT_SHORTCUTS_RELOADING_READY_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_UNAVAILABLE", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_EMPTY_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING_GRIDINFO", 
    "CHAT_SHORTCUTS_SUPPORTING_ALLY", 
    "CHAT_SHORTCUTS_THANKS", 
    "CHAT_SHORTCUTS_TURN_BACK", 
    "COLORSETTINGSTIPPANEL_BTNLABEL", 
    "COMMANDERCAM_HINT_DESCRIPTION", 
    "CONSUMABLES_PANEL_EQUIPMENT_COOLDOWNSECONDS", 
    "CONSUMABLES_PANEL_EQUIPMENT_TOOLTIP_EMPTY", 
    "COUNTRIBBONS_MULTISEPARATOR", 
    "CRUISE_CTRL_SPEEDMETRIC", 
    "DAMAGEINDICATOR_FRIENDLYFIRE_NODAMAGELABEL", 
    "DAMAGEINDICATOR_MULTIPLIER", 
    "DAMAGELOG_MULTIPLIER", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_CR", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_HE", 
    "DAMAGELOG_SHELLTYPE_HIGH_EXPLOSIVE", 
    "DAMAGELOG_SHELLTYPE_HOLLOW_CHARGE", 
    "DAMAGE_PANEL_CREW_COMMANDER_DESTROYED", 
    "DAMAGE_PANEL_CREW_COMMANDER_NORMAL", 
    "DAMAGE_PANEL_CREW_DRIVER_DESTROYED", 
    "DAMAGE_PANEL_CREW_DRIVER_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER1_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER2_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER1_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER2_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_NORMAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_NORMAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_NORMAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_ENGINE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_GUN_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_GUN_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_GUN_NORMAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_RADIO_NORMAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TRACK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_NORMAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_WHEEL_NORMAL", 
    "DANGER_ZONE_INDICATOR", 
    "DESTROYTIMER_LIFTOVER", 
    "DEVICES_AMMO_BAY", 
    "DEVICES_CHASSIS", 
    "DEVICES_ENGINE", 
    "DEVICES_FUEL_TANK", 
    "DEVICES_GUN", 
    "DEVICES_LEFT_TRACK", 
    "DEVICES_RADIO", 
    "DEVICES_RIGHT_TRACK", 
    "DEVICES_SURVEING_DEVICE", 
    "DEVICES_TRACK", 
    "DEVICES_TRACK_LEFT", 
    "DEVICES_TRACK_MAIN", 
    "DEVICES_TRACK_OUTER", 
    "DEVICES_TRACK_RIGHT", 
    "DEVICES_TURRET_ROTATOR", 
    "DEVICES_WHEEL", 
    "DEVMAPS_HINT_DESCRIPTION", 
    "DEVMAPS_HINT_PRESS", 
    "DEVMAPS_MAPINFO_INFO", 
    "DEVMAPS_MAPINFO_TEXT", 
    "DISTANCE_METERS", 
    "DYNAMICSQUAD_ALLY_ADD", 
    "DYNAMICSQUAD_ALLY_ANONYMIZED_CLAN", 
    "DYNAMICSQUAD_ALLY_ANONYMIZED_NOCLAN", 
    "DYNAMICSQUAD_ALLY_DISABLED", 
    "DYNAMICSQUAD_ALLY_RECEIVED", 
    "DYNAMICSQUAD_ALLY_WASSENT", 
    "DYNAMICSQUAD_ENEMY_ADD", 
    "DYNAMICSQUAD_ENEMY_DISABLED", 
    "DYNAMICSQUAD_ENEMY_RECEIVED", 
    "DYNAMICSQUAD_ENEMY_WASSENT", 
    "DYNAMICSQUAD_HINT_VOIPTOGGLEKEYLEFT", 
    "DYNAMICSQUAD_HINT_VOIPTOGGLEKEYRIGHT", 
    "DYNAMICSQUAD_INVITE", 
    "EFFICIENCYRIBBONS_AIRSTRIKEDMG", 
    "EFFICIENCYRIBBONS_ARMOR", 
    "EFFICIENCYRIBBONS_ARTILLERYDMG", 
    "EFFICIENCYRIBBONS_ASSISTBYABILITY", 
    "EFFICIENCYRIBBONS_ASSISTSPOT", 
    "EFFICIENCYRIBBONS_ASSISTSTUN", 
    "EFFICIENCYRIBBONS_ASSISTTRACK", 
    "EFFICIENCYRIBBONS_BERSERKER", 
    "EFFICIENCYRIBBONS_BONUSRIBBON", 
    "EFFICIENCYRIBBONS_BURN", 
    "EFFICIENCYRIBBONS_CANNONDMG", 
    "EFFICIENCYRIBBONS_CAPTURE", 
    "EFFICIENCYRIBBONS_CRITS", 
    "EFFICIENCYRIBBONS_DAMAGE", 
    "EFFICIENCYRIBBONS_DAMAGEBYBATTLESHIP", 
    "EFFICIENCYRIBBONS_DAMAGEBYDESTROYER", 
    "EFFICIENCYRIBBONS_DAMAGEBYMINEFIELD", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYCLINGBRANDER", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYCORRODINGSHOT", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYFIRECIRCLE", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYTHUNDERSTRIKE", 
    "EFFICIENCYRIBBONS_DEATHZONE", 
    "EFFICIENCYRIBBONS_DEFENCE", 
    "EFFICIENCYRIBBONS_DEFENDERBONUS", 
    "EFFICIENCYRIBBONS_DESTRUCTIBLEDAMAGED", 
    "EFFICIENCYRIBBONS_DESTRUCTIBLEDESTROYED", 
    "EFFICIENCYRIBBONS_DESTRUCTIBLESDEFENDED", 
    "EFFICIENCYRIBBONS_ENEMYSECTORCAPTURED", 
    "EFFICIENCYRIBBONS_ENUM", 
    "EFFICIENCYRIBBONS_FIREDAMAGEZONE", 
    "EFFICIENCYRIBBONS_HEALTHADDED", 
    "EFFICIENCYRIBBONS_HEROCKET", 
    "EFFICIENCYRIBBONS_KILL", 
    "EFFICIENCYRIBBONS_MINEFIELDZONE", 
    "EFFICIENCYRIBBONS_RAM", 
    "EFFICIENCYRIBBONS_RECEIVEDBURN", 
    "EFFICIENCYRIBBONS_RECEIVEDBYCLINGBRANDER", 
    "EFFICIENCYRIBBONS_RECEIVEDBYCORRODINGSHOT", 
    "EFFICIENCYRIBBONS_RECEIVEDBYFIRECIRCLE", 
    "EFFICIENCYRIBBONS_RECEIVEDBYMINEFIELD", 
    "EFFICIENCYRIBBONS_RECEIVEDBYSMOKE", 
    "EFFICIENCYRIBBONS_RECEIVEDBYTHUNDERSTRIKE", 
    "EFFICIENCYRIBBONS_RECEIVEDCRITS", 
    "EFFICIENCYRIBBONS_RECEIVEDDAMAGE", 
    "EFFICIENCYRIBBONS_RECEIVEDDMGBYSPAWNEDBOT", 
    "EFFICIENCYRIBBONS_RECEIVEDHEROCKET", 
    "EFFICIENCYRIBBONS_RECEIVEDRAM", 
    "EFFICIENCYRIBBONS_RECEIVEDWORLDCOLLISION", 
    "EFFICIENCYRIBBONS_SPAWNEDBOTDMG", 
    "EFFICIENCYRIBBONS_SPOTTED", 
    "EFFICIENCYRIBBONS_STATICDEATHZONE", 
    "EFFICIENCYRIBBONS_STUN", 
    "EFFICIENCYRIBBONS_VEHICLERECOVERY", 
    "EFFICIENCYRIBBONS_WORLDCOLLISION", 
    "EFFICIENCYRIBBONS_ZONEBLIZZARD", 
    "EFFICIENCYRIBBONS_ZONEFIRE", 
    "EFFICIENCYRIBBONS_ZONEFOG", 
    "EFFICIENCYRIBBONS_ZONERAIN", 
    "EFFICIENCYRIBBONS_ZONESANDSTORM", 
    "EFFICIENCYRIBBONS_ZONESMOKE", 
    "EFFICIENCYRIBBONS_ZONETORNADO", 
    "EPIC_PLAYERS_PANEL_STATE_HIDDEN_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_HIDDEN_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_HIDDEN_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_PLAYER_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_PLAYER_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_PLAYER_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_TANK_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_TANK_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_TANK_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_SHORT_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_SHORT_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_SHORT_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_TOGGLE_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_TOGGLE_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_TOGGLE_NOTE", 
    "FLAGNOTIFICATION_FLAGABSORBED", 
    "FLAGNOTIFICATION_FLAGCAPTURED", 
    "FLAGNOTIFICATION_FLAGDELIVERED", 
    "FLAGNOTIFICATION_FLAGINBASE", 
    "FLAGS_TIMER", 
    "FORTCONSUMABLES_TIMER_POSTFIX", 
    "GRILLE_STATUS_RELOAD", 
    "GRILLE_STATUS_SPEEDLIMIT", 
    "HELPSCREEN_HINT_DESCRIPTION", 
    "HELPSCREEN_HINT_PRESS", 
    "HELPSCREEN_MAPBOX_DESCRIPTION", 
    "HELPSCREEN_MAPBOX_PRESS", 
    "HELPSCREEN_PILLBOX_DESCRIPTION_ENTER", 
    "HELPSCREEN_PILLBOX_DESCRIPTION_EXITPILLBOX", 
    "HELPSCREEN_PILLBOX_DESCRIPTION_EXITSIEGE", 
    "HELPSCREEN_PILLBOX_NOBINDING", 
    "HELPSCREEN_PILLBOX_PRESS", 
    "HINT_NOBINDINGKEY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.chat_example

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.chat_shortcuts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.efficiencyribbons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.getRewardWindowBtnLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.getRewardWindowDescText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.getRewardWindowHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.getRewardWindowSubHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.siegeModeHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "clear", 
    "delay", 
    "delayable", 
    "isDelayerProcessed", 
    "isSkipable", 
    "processDelayer", 
    "skip", 
    "skipListenerNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.delay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName, notification, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.delayable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.isDelayerProcessed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.isSkipable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.processDelayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.skip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.skipListenerNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wrapper)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_setViewSnapshot", 
    "_startTick", 
    "_stopTick", 
    "_tick", 
    "_timeInterval", 
    "clear"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer._setViewSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer._startTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer._stopTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer._tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.R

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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_finishTime", 
    "_hideView", 
    "_secondInRow", 
    "_showView", 
    "_startTick", 
    "_startTime", 
    "_stopTick", 
    "_totalTime", 
    "_typeID", 
    "_viewID", 
    "_viewObject", 
    "clear", 
    "finishTime", 
    "hide", 
    "show", 
    "totalTime", 
    "typeID", 
    "viewID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent._hideView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent._showView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBubble)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent._startTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent._stopTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.finishTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.totalTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.typeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.viewID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "_TimersPanel__hasOverlappingMechanic", 
    "_TimersPanel__hideAll", 
    "_TimersPanel__initData", 
    "_TimersPanel__onCameraChanged", 
    "_TimersPanel__onCrosshairViewChanged", 
    "_TimersPanel__onVehicleControlling", 
    "_TimersPanel__playDeathZoneSound", 
    "_TimersPanel__playStunSoundIfNeed", 
    "_TimersPanel__setFireInVehicle", 
    "_TimersPanel__setVehicleInMapDeathZone", 
    "_TimersPanel__setVehicleInWaringZone", 
    "_TimersPanel__showCaptureBlockTimer", 
    "_TimersPanel__showStunTimer", 
    "_TimersPanel__showTargetDesignatorSpottedWarningTimer", 
    "_TimersPanel__stopSound", 
    "_TimersPanel__updateDangerZoneWarningNotification", 
    "_TimersPanel__updateHealingTimer", 
    "_TimersPanel__updatePanelPosition", 
    "_TimersPanel__updateRepairingTimer", 
    "_TimersPanel__updateSmokeTimer", 
    "_dispose", 
    "_generateMainTimersData", 
    "_generateSecondaryTimersData", 
    "_getInspireSecondaryTimerText", 
    "_getNotificationTimerData", 
    "_getTimersCollectionCls", 
    "_hideTimer", 
    "_onVehicleStateUpdated", 
    "_populate", 
    "_showDeathZoneTimer", 
    "_showDestroyTimer", 
    "_showTimer", 
    "_updateInspireTimer", 
    "lobbyContext", 
    "sessionProvider"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta", 
    "gui.shared.utils.MethodsRules.MethodsRules"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__hasOverlappingMechanic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vTypeDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__hideAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__initData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__onCameraChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__onCrosshairViewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__playDeathZoneSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__playStunSoundIfNeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__setFireInVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInFire)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__setVehicleInMapDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__setVehicleInWaringZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__showCaptureBlockTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__showStunTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__showTargetDesignatorSpottedWarningTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__stopSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__updateDangerZoneWarningNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__updateHealingTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSourceVehicle, isInactivation, endTime, duration, senderKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__updatePanelPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__updateRepairingTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSourceVehicle, isInactivation, endTime, duration, senderKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__updateSmokeTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, smokeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._generateMainTimersData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._generateSecondaryTimersData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._getInspireSecondaryTimerText

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._getNotificationTimerData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._getTimersCollectionCls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._hideTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._showDeathZoneTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._showDestroyTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._showTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._updateInspireTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "as_hideS", 
    "as_hideSecondaryTimerS", 
    "as_setInitDataS", 
    "as_setSecondaryTimeSnapshotS", 
    "as_setSecondaryTimerTextS", 
    "as_setSpeedS", 
    "as_setTimeInSecondsS", 
    "as_setTimeSnapshotS", 
    "as_setTimerTextS", 
    "as_setVerticalOffsetS", 
    "as_showS", 
    "as_showSecondaryTimerS", 
    "as_turnOnStackViewS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_hideS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timerTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_hideSecondaryTimerS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, secTimerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setInitDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setSecondaryTimeSnapshotS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, secTimerID, totalSeconds, currentTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setSecondaryTimerTextS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setSpeedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setTimeInSecondsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timerTypeID, totalSeconds, currentTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setTimeSnapshotS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timerTypeID, totalSeconds, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setTimerTextS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setVerticalOffsetS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offsetY)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_showS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timerTypeID, timerViewTypeID, isBubble)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_showSecondaryTimerS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, secTimerID, totalSeconds, currentTime, secondInRow, isRestored)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_turnOnStackViewS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.VEHICLE_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.VehicleMechanicKeys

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

### gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_hideView", 
    "_isRestored", 
    "_showView", 
    "_startTick", 
    "_stopTick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer._hideView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer._showView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBubble)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer._startTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer._stopTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimerMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_clazz", 
    "_panel", 
    "_timers", 
    "addSecondaryTimer", 
    "addTimer", 
    "clear", 
    "removeSecondaryTimer", 
    "removeTimer", 
    "removeTimers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection.addSecondaryTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection.addTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection.removeSecondaryTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection.removeTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection.removeTimers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._MAX_DISPLAYED_SECONDARY_STATUS_TIMERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_hideView", 
    "_isRestored", 
    "_setViewSnapshot", 
    "_showView"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer._hideView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer._setViewSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer._showView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBubble)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_PythonTimerMixin__onReplayPaused", 
    "clear"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin._PythonTimerMixin__onReplayPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPaused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._RegularStackTimersCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimerMixin", 
    "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._RegularTimersCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimerMixin", 
    "gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._ReplayStackTimersCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin", 
    "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._ReplayTimersCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin", 
    "gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_StackTimersCollection__evaluateMultipleStatusStates", 
    "_StackTimersCollection__findNextPriorityByPriorityMap", 
    "_StackTimersCollection__setNextPriorityTimer", 
    "_TIMERS_PRIORITY", 
    "_currentSecondaryTimers", 
    "_currentTimer", 
    "_maxDisplayedSecondaryTimers", 
    "_priorityMap", 
    "_prioritySecondaryMap", 
    "addSecondaryTimer", 
    "addTimer", 
    "clear", 
    "getActiveSecondaryTimerIDs", 
    "getTimer", 
    "hasActiveSecondaryTimer", 
    "removeSecondaryTimer", 
    "removeTimer", 
    "removeTimers"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection._StackTimersCollection__evaluateMultipleStatusStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection._StackTimersCollection__findNextPriorityByPriorityMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection._StackTimersCollection__setNextPriorityTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.addSecondaryTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.addTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.getActiveSecondaryTimerIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.getTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.hasActiveSecondaryTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.removeSecondaryTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.removeTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.removeTimers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._TIMER_STATES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "BERSERKER", 
    "CAPTURE_BLOCK", 
    "COMP7_AGGRESSIVE_DETECTION", 
    "COMP7_ALLY_SUPPORT", 
    "COMP7_AOE_HEAL", 
    "COMP7_AOE_INSPIRE", 
    "COMP7_ARTYLLERY_SUPPORT", 
    "COMP7_BERSERK", 
    "COMP7_CONCENTRATION", 
    "COMP7_FAST_RECHARGE", 
    "COMP7_HUNTER", 
    "COMP7_ILLUMINATION_FLARE", 
    "COMP7_JUGGERNAUT", 
    "COMP7_MARCH", 
    "COMP7_POINT_RECON", 
    "COMP7_RISKY_ATTACK", 
    "COMP7_RISKY_ATTACK_HEAL", 
    "COMP7_SNIPER", 
    "COMP7_SURE_SHOT", 
    "CORRODING_SHOT", 
    "CRITICAL_VIEW", 
    "DAMAGING_SMOKE", 
    "DAMAGING_ZONE", 
    "DANGER_ZONE", 
    "DEATH_ZONE", 
    "DROWN", 
    "EVENT_WARNING", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "GAS_ATTACK", 
    "HALF_OVERTURNED", 
    "HEALING", 
    "HEALING_CD", 
    "HP_RESTORE_ON_DAMAGE", 
    "INSPIRE", 
    "INSPIRE_CD", 
    "INSPIRE_INACTIVATION_SOURCE", 
    "INSPIRE_SOURCE", 
    "LOOT_PICKUP", 
    "MAP_DEATH_ZONE", 
    "ORANGE_ZONE", 
    "OVERTURNED", 
    "POI_BLOCKED_NOT_INVADER", 
    "POI_BLOCKED_NOT_USED_ABILITY", 
    "POI_BLOCKED_OVERTURNED", 
    "POI_CAPTURING", 
    "POI_CAPTURING_INTERRUPTED", 
    "POI_COOLDOWN", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIRING_CD", 
    "RESUPPLY", 
    "SECTOR_AIRSTRIKE", 
    "SHOT_PASSION", 
    "SMOKE", 
    "STEALTH_RADAR", 
    "STEALTH_RADAR_INACTIVE", 
    "STUN", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "THUNDER_STRIKE", 
    "UNDER_FIRE", 
    "WARNING_VIEW", 
    "WARNING_ZONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "addTimer", 
    "clear", 
    "removeTimer", 
    "removeTimers"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection.addTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection.removeTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection.removeTimers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._VERTICAL_SHIFT_WITH_AUTOLOADER_IN_SNIPER_MODE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._hideTimerView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typeID, view)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel._logger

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

### gui.Scaleform.daapi.view.battle.shared.timers_panel._showTimerView

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.almostEqual

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.cmp

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.defaultdict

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

### gui.Scaleform.daapi.view.battle.shared.timers_panel.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_panel.defaultdict"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.g_replayEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "_ReplayEvents__isLastWarpRewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onPlaybackSpeedChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isRecording", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpFinish", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPause", 
      "type": "Event.Event"
    }, 
    {
      "name": "onWatcherNotify", 
      "type": "Event.Event"
    }, 
    {
      "name": "onMuteSound", 
      "type": "Event.Event"
    }, 
    {
      "name": "onReplayTerminated", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_ReplayEvents__isPlaying", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpStart", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReplayEvents._ReplayEvents"
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.hasVehicleDescrMechanic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.isAutoReloadGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gun)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.timers_panel.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.timers_panel._RegularStackTimersCollection - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimerMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._RegularStackTimersCollection - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.BattleRoyaleEquipments - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._ReplayTimersCollection - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._ReplayTimersCollection - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel - **IMPORTS** -> gui.battle_control.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer._startTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.PythonTimer._tick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer._hideView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer._showView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer._startTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimer._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.BATTLE_NOTIFICATIONS_TIMER_COLORS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.timers_panel - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.delayable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.delay (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.isSkipable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.skip (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.skipListenerNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.processDelayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.MethodsRules.isDelayerProcessed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setVerticalOffsetS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setTimerTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setSpeedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_showSecondaryTimerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_hideSecondaryTimerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setSecondaryTimeSnapshotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_hideS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_showS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_turnOnStackViewS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setTimeInSecondsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setSecondaryTimerTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanelMeta.as_setTimeSnapshotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.BATTLE_NOTIFICATIONS_TIMER_LINKAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.removeTimers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.getTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.hasActiveSecondaryTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection._StackTimersCollection__evaluateMultipleStatusStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.removeSecondaryTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection._StackTimersCollection__findNextPriorityByPriorityMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.removeTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.getActiveSecondaryTimerIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.addTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection.addSecondaryTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection._StackTimersCollection__setNextPriorityTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.efficiencyribbons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.getRewardWindowBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.chat_shortcuts (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.getRewardWindowHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.chat_example (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.getRewardWindowDescText (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.getRewardWindowSubHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.INGAME_GUI.siegeModeHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel - **IMPORTS** -> math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.defaultdict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.defaultdict.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimerMixin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **INHERITS** -> gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **INHERITS** -> gui.shared.utils.MethodsRules.MethodsRules (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._showDestroyTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__initData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__updateSmokeTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__setFireInVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__showCaptureBlockTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._showDeathZoneTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__setVehicleInMapDeathZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._updateInspireTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__updateDangerZoneWarningNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__updatePanelPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__hasOverlappingMechanic (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__showStunTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._getNotificationTimerData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._hideTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__stopSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._getInspireSecondaryTimerText (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__hideAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__playDeathZoneSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._generateMainTimersData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__updateHealingTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._generateSecondaryTimersData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__showTargetDesignatorSpottedWarningTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._getTimersCollectionCls (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__updateRepairingTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__playStunSoundIfNeed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__onCameraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._TimersPanel__setVehicleInWaringZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel._showTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._TIMER_STATES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer._hideView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer._showView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimer._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **INHERITS** -> components_base.component_controller.ComponentController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getMarkerPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.handleAxisEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.setKillerVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onVehicleDeath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isHullLockEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__setInitialControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.notifyCameraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.selectPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__setupCtrls (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getDesiredShotPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isMagneticAimEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.showServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.enableDynamicCamera (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.activatePostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isControlModeChangeAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isAllowToSwitchPositionOrFPV (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.ctrls (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onSpecificImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getKillerVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.updateDualAccGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.updateClientGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getTargeting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isCameraDynamic (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__checkSections (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onVehicleCollision (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isSniperStabilized (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.switchAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onProjectileHit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.setAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isTwinGun (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.handleKeyEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.ctrl (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.handleMouseEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.setAimingMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.updateServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getAimingMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onVehicleShaken (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.enableHullLock (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.reloadDynamicSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isFlashBangAllowed (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isToControlModeSwitchEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isDetached (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.setForcedGuiControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__onRecreateDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.setGUIVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onControlModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._readCfg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.setObservedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.getDeathReason (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isSPG (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onObserverControlModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.updateShootingStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onExplosionImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.remoteCameraSender (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isObserverFPV (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isGuiVisible (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__identifyVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.prerequisites (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__adjustImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.onMinimapClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.showClientGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isATSPG (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__constructComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler._AvatarInputHandler__onArenaStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.ctrlModeName (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.deactivatePostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.AvatarInputHandler.isDualGun (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.timers_panel - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin._PythonTimerMixin__onReplayPaused (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.finishTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.typeID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.show (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent._startTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.totalTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent._showView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent._hideView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimerComponent.viewID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_panel - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.timers_panel - **EXPOSES_RUNTIME_INSTANCE** -> ReplayEvents._ReplayEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection.removeTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection.addTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection.addSecondaryTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection.removeTimers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection.removeSecondaryTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.timers_panel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._RegularTimersCollection - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._ActionScriptTimerMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._RegularTimersCollection - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel.CROSSHAIR_VIEW_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._ReplayStackTimersCollection - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._PythonTimerMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._ReplayStackTimersCollection - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._StackTimersCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._BaseTimersCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection.addTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection.removeTimers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection.removeTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_panel._TimersCollection.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_panel - **IMPORTS** -> typing (Runtime module namespace reference)