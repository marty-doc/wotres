# gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items
- **Objects:** 298
- **Updated:** 2026-12-02 11:00:53

## Objects

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 59, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "AvatarInputHandler", 
    "BATTLE_NOTIFICATIONS_TIMER_TYPES", 
    "BigWorld", 
    "BuffSN", 
    "CTRL_MODE_NAME", 
    "CallbackDelayer", 
    "DamagingSmokeSN", 
    "DeathZoneDamagingSN", 
    "DeathZoneDangerSN", 
    "DeathZoneWarningSN", 
    "DestroyMiscTimerSN", 
    "DrownSN", 
    "EnemySmokeSN", 
    "FireSN", 
    "HalfOverturnedSN", 
    "HealingCooldownSN", 
    "HealingSN", 
    "IBattleSessionProvider", 
    "InspireCooldownSN", 
    "InspireInactivationSourceSN", 
    "InspireSN", 
    "InspireSourceSN", 
    "LocalizationProvider", 
    "OverturnedSN", 
    "PersonalDeathZoneSN", 
    "R", 
    "RepairingCooldownSN", 
    "RepairingSN", 
    "SimpleSnapshotHandler", 
    "SmokeSN", 
    "StaticDeathZoneSN", 
    "StatusNotificationItem", 
    "StunSN", 
    "TIMER_VIEW_STATE", 
    "TimeSnapshotHandler", 
    "TimerSN", 
    "UnderFireSN", 
    "VEHICLE_MISC_STATUS", 
    "VEHICLE_VIEW_STATE", 
    "VehicleStateSN", 
    "_BaseHealingSN", 
    "_BaseRepairingSN", 
    "_DeathZoneSN", 
    "_DestroyTimerSN", 
    "_InspireBaseSN", 
    "_OverturnedBaseSN", 
    "_SmokeBase", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "dependency", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS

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

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler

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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__adjustImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, impulseDir, impulseValue, camera, impulsePosition, vehicleSensitivity, impulseReason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__checkSections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__constructComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__identifyVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__onArenaStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStatic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__setInitialControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__setupCtrls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._readCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.activatePostmortem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.ctrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.ctrlModeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.ctrls

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.deactivatePostmortem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.enableDynamicCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.enableHullLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getAutorotation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getDeathReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getKillerVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getMarkerPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getTargeting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.handleAxisEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers, Controls and Input

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers, Controls and Input

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isATSPG

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isAllowToSwitchPositionOrFPV

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isCameraDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isControlModeChangeAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isDetached

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isDualGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isFlashBangAllowed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isGuiVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isHullLockEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isMagneticAimEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isObserverFPV

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isSPG

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isSniperStabilized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isToControlModeSwitchEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isTwinGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.notifyCameraChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onControlModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onExplosionImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, impulseValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worldPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onObserverControlModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onProjectileHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, caliber, sensitivity, isOwnShot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onSpecificImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onVehicleCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, impactVelocity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onVehicleDeath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, exploded)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onVehicleShaken

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.reloadDynamicSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.remoteCameraSender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.selectPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.setAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.setAutorotation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.setForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.setGUIVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.setKillerVehicleID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.setObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.showClientGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isShown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.showServerGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isShown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.switchAutorotation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.updateClientGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.updateDualAccGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.updateServerGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.updateShootingStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, canShoot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BATTLE_NOTIFICATIONS_TIMER_TYPES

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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getInActivationState", 
    "_isValidForUpdateVisibility", 
    "_update", 
    "_updateTimeValues"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN._getInActivationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN._isValidForUpdateVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN._updateTimeValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CTRL_MODE_NAME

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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer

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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DamagingSmokeSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getTitle", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DamagingSmokeSN._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DamagingSmokeSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DamagingSmokeSN.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DamagingSmokeSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_canBeShown", 
    "_getSupportedLevel", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN._canBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN._getSupportedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_canBeShown", 
    "_getSupportedLevel", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN._canBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN._getSupportedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_canBeShown", 
    "_getSupportedLevel", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN._canBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN._getSupportedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getSupportedMiscStatus", 
    "_update", 
    "getItemID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN._getSupportedMiscStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN.getItemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getSupportedLevel", 
    "_getSupportedMiscStatus", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN._getSupportedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN._getSupportedMiscStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.EnemySmokeSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getTitle", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.EnemySmokeSN._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.EnemySmokeSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.EnemySmokeSN.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.EnemySmokeSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_update", 
    "getItemID", 
    "getViewTypeID", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN.getItemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HalfOverturnedSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getSupportedLevel", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HalfOverturnedSN._getSupportedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HalfOverturnedSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HalfOverturnedSN.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HalfOverturnedSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getInActivationState", 
    "_getTitle", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseHealingSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN._getInActivationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getInActivationState", 
    "_getTitle", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseHealingSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN._getInActivationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireCooldownSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getInActivationState", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireCooldownSN._getInActivationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireCooldownSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireCooldownSN.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireCooldownSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireInactivationSourceSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getInActivationState", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireInactivationSourceSN._getInActivationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireInactivationSourceSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireInactivationSourceSN.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireInactivationSourceSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getInActivationState", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSN._getInActivationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSN.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getInActivationState", 
    "_getTitle", 
    "_shouldProcessInspireSource", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN"
  ]
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN._getInActivationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN._shouldProcessInspireSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_stringResource"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider._stringResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.OverturnedSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getSupportedLevel", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.OverturnedSN._getSupportedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.OverturnedSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.OverturnedSN.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.OverturnedSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_PersonalDeathZoneSN__hideTimer", 
    "_getDescription", 
    "_update", 
    "destroy", 
    "getItemID", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN._PersonalDeathZoneSN__hideTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN.getItemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingCooldownSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getInActivationState", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingCooldownSN._getInActivationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingCooldownSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingCooldownSN.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingCooldownSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getInActivationState", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingSN._getInActivationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingSN.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SimpleSnapshotHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "setTimeParams"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SimpleSnapshotHandler.setTimeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime, finishTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SimpleSnapshotHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SmokeSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getTitle", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SmokeSN._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SmokeSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SmokeSN.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SmokeSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getDescription", 
    "_getSupportedLevel", 
    "_update", 
    "getItemID", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN._getSupportedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN.getItemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "NOT_CHANGE_DEFAULT_ICON", 
    "_getIsPulseVisible", 
    "_sendUpdate", 
    "_setVisible", 
    "destroy", 
    "getItemID", 
    "getVO", 
    "getViewTypeID", 
    "isVisible", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem._getIsPulseVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem._sendUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem._setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem.getItemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getTitle", 
    "_update", 
    "getItemID", 
    "getViewTypeID", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN.getItemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TIMER_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CRITICAL", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "destroy", 
    "getCurrentTimeSnapshot", 
    "setTimeParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler.getCurrentTimeSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler.setTimeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime, finishTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_TimerSN__applySnapshot", 
    "_TimerSN__destroyHandler", 
    "_updateTimeParams", 
    "destroy", 
    "getVO", 
    "setTimeHandler"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN._TimerSN__applySnapshot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN._TimerSN__destroyHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN._updateTimeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime, finishTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN.setTimeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clazz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_update", 
    "getItemID", 
    "getViewTypeID", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN.getItemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN.getViewTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VEHICLE_MISC_STATUS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "DESTROYED_DEVICE_IS_REPAIRING", 
    "DUALGUN_CHARGER_STATE", 
    "IN_DEATH_ZONE", 
    "IS_OBSERVED_BY_ENEMY", 
    "OTHER_VEHICLE_DAMAGED_DEVICES_VISIBLE", 
    "SIEGE_MODE_STATE_CHANGED", 
    "VEHICLE_DROWN_WARNING", 
    "VEHICLE_IS_OVERTURNED", 
    "_NOT_USED"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VEHICLE_VIEW_STATE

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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_HIDE_STATES_TRIGGERS", 
    "_VehicleStateSN__onCameraChanged", 
    "_VehicleStateSN__onEquipmentComponentUpdated", 
    "_VehicleStateSN__onVehicleStateUpdated", 
    "_VehicleStateSN__update", 
    "_getDescription", 
    "_getEquipmentName", 
    "_getTitle", 
    "_onVehicleControlling", 
    "_sessionProvider", 
    "_setIsCameraFixed", 
    "_subscribeOnVehControlling", 
    "_update", 
    "_updateText", 
    "destroy", 
    "isVisible", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.components.StatusNotificationItem"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._VehicleStateSN__onCameraChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._VehicleStateSN__onEquipmentComponentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, vehicleID, equipmentInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._VehicleStateSN__onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._VehicleStateSN__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._getEquipmentName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._setIsCameraFixed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._subscribeOnVehControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._updateText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseHealingSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getItemID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseHealingSN.getItemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseHealingSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getTitle", 
    "getItemID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN.getItemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_canBeShown", 
    "_getDescription", 
    "_update", 
    "getItemID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN._canBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN.getItemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_ANY_SUPPORTED_LEVEL", 
    "_getSupportedLevel", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN._getSupportedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getTitle", 
    "_isValidForUpdateVisibility", 
    "_shouldProcessInspireSource", 
    "getItemID", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN._isValidForUpdateVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN._shouldProcessInspireSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN.getItemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDescription", 
    "_getSupportedMiscStatus"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN._getDescription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN._getSupportedMiscStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getSmokeData", 
    "_update", 
    "getItemID", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase._getSmokeData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, smokesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase.getItemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase"
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN.getItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN._PersonalDeathZoneSN__hideTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN._getDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.PersonalDeathZoneSN.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN._canBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN._getSupportedLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SimpleSnapshotHandler - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SimpleSnapshotHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SimpleSnapshotHandler.setTimeParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase._getSmokeData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase.getItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN.getItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN._getSupportedMiscStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireInactivationSourceSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireInactivationSourceSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireInactivationSourceSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireInactivationSourceSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireInactivationSourceSN._getInActivationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSN._getInActivationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HalfOverturnedSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HalfOverturnedSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HalfOverturnedSN._getSupportedLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HalfOverturnedSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HalfOverturnedSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseHealingSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN._getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN._getInActivationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingSN._getInActivationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler.setTimeParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler.getCurrentTimeSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DamagingSmokeSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DamagingSmokeSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DamagingSmokeSN._getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DamagingSmokeSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DamagingSmokeSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireCooldownSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireCooldownSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireCooldownSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireCooldownSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireCooldownSN._getInActivationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider._stringResource (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseHealingSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN._getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN._getInActivationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN._canBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN._getSupportedLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN.getItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN._getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem.getItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem._getIsPulseVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem._sendUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StatusNotificationItem._setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN.getItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN._isValidForUpdateVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN._shouldProcessInspireSource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN._getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingCooldownSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseRepairingSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingCooldownSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingCooldownSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingCooldownSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingCooldownSN._getInActivationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN._TimerSN__destroyHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN.setTimeHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN._TimerSN__applySnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN._updateTimeParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN._getSupportedMiscStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN._getDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseHealingSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseHealingSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._BaseHealingSN.getItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN._canBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN._getSupportedLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN.getItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.UnderFireSN._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BATTLE_NOTIFICATIONS_TIMER_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **INHERITS** -> components_base.component_controller.ComponentController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getMarkerPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.handleAxisEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.setKillerVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onVehicleDeath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isHullLockEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__setInitialControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.notifyCameraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.selectPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__setupCtrls (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getDesiredShotPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isMagneticAimEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.showServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.enableDynamicCamera (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.activatePostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isControlModeChangeAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isAllowToSwitchPositionOrFPV (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.ctrls (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onSpecificImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getKillerVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.updateDualAccGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.updateClientGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getTargeting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isCameraDynamic (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__checkSections (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onVehicleCollision (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isSniperStabilized (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.switchAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onProjectileHit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.setAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isTwinGun (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.handleKeyEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.ctrl (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.handleMouseEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.setAimingMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.updateServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getAimingMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onVehicleShaken (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.enableHullLock (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.reloadDynamicSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isFlashBangAllowed (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isToControlModeSwitchEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isDetached (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.setForcedGuiControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__onRecreateDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.setGUIVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onControlModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._readCfg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.setObservedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.getDeathReason (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isSPG (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onObserverControlModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.updateShootingStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onExplosionImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.remoteCameraSender (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isObserverFPV (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isGuiVisible (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__identifyVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.prerequisites (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__adjustImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.onMinimapClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.showClientGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isATSPG (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__constructComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler._AvatarInputHandler__onArenaStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.ctrlModeName (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.deactivatePostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.AvatarInputHandler.isDualGun (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN._updateTimeValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN._isValidForUpdateVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN._getInActivationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN.getItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.FireSN._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN.getItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN._getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StunSN._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN._getSupportedMiscStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DrownSN._getSupportedLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN.getItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN._getSupportedLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN._getDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN._getSupportedLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.OverturnedSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.OverturnedSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.OverturnedSN._getSupportedLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.OverturnedSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.OverturnedSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.EnemySmokeSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.EnemySmokeSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.EnemySmokeSN._getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.EnemySmokeSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.EnemySmokeSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.components.StatusNotificationItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._updateText (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._setIsCameraFixed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._VehicleStateSN__onEquipmentComponentUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._subscribeOnVehControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._VehicleStateSN__onCameraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._VehicleStateSN__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._getDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._getEquipmentName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN._VehicleStateSN__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TIMER_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN.getItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN._canBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DeathZoneSN._getDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SmokeSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._SmokeBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SmokeSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SmokeSN._getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SmokeSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SmokeSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._InspireBaseSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN._getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN._getInActivationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN._shouldProcessInspireSource (Runtime class dictionary)