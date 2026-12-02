# cgf_components.cgf_client_module

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/cgf_components.cgf_client_module
- **Objects:** 350
- **Updated:** 2026-12-02 10:57:53

## Objects

### cgf_components.cgf_client_module

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/cgf_client_module.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 151, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "AcceleratorStatusTrackerComponent", 
    "AcceleratorStatusTrackerComponentSystem", 
    "AccuracyStacksMechanicSystem", 
    "ArenaCameraSystem", 
    "ArmorInspectorComponent", 
    "ArmorInspectorSystem", 
    "ArtilleryFortColorComponent", 
    "AssemblingStagesComponent", 
    "AttackArtilleryFortColorSystem", 
    "AuditionsSystem", 
    "AvatarAttachedVehicleWatcherComponent", 
    "AvatarAttachedVehicleWatcherSystem", 
    "BigWorld", 
    "BustleFeedVariableStorageCachingSystem", 
    "CGF", 
    "CameraComponents", 
    "CgfStateMachine", 
    "ChangeModelOnColorBlindComponent", 
    "ChangeModelOnColorBlindComponentSystem", 
    "ChangeModelOnDeathComponent", 
    "ClickSystem", 
    "ClickVSEComponentsSystem", 
    "ClientAbilitiesModule", 
    "ClientArmorInspectorModule", 
    "ClientCommonModule", 
    "ClientKillCamModule", 
    "ClientSelectableComponentsSystem", 
    "ClientUiModule", 
    "ClientVehicleAbilitiesModule", 
    "ClientWorld", 
    "ColorComponent", 
    "ColorSystem", 
    "CombatMarker", 
    "CombatMarkerSystem", 
    "CommonTankAppearanceActivateSystem", 
    "CommonTankAppearanceUpdateSystem", 
    "CompoundAppearanceDirtUpdateSystem", 
    "CrashedTracksController", 
    "CrashedTracksSystem", 
    "CrestMovingEffectsComponent", 
    "CrestMovingEffectsSystem", 
    "CustomEffectManager", 
    "CustomEffectManagerSystem", 
    "DeathComponentSystem", 
    "DestructibleEntityStatesSystem", 
    "DetachedTurretSystem", 
    "EffectOnDeathComponent", 
    "EffectOnShotComponent", 
    "GFMarkersCreatorSystem", 
    "GenericComponents", 
    "GpuDecals", 
    "GunAuditionsSystem", 
    "HAS_DEV_RESOURCES", 
    "HangarAppearanceSystem", 
    "HangarCameraModule", 
    "HangarCameraSystem", 
    "HangarOperationsComponent", 
    "HangarOperationsModule", 
    "HangarOperationsSystem", 
    "HangarSelectionModule", 
    "HighlightComponent", 
    "HighlightSystem", 
    "Highlighter", 
    "HighlighterSystem", 
    "HoverGroupSystem", 
    "HoverGroupTrackerComponent", 
    "HoverSoundComponent", 
    "HoverSystem", 
    "HoverableComponent", 
    "HullAimingController", 
    "HullAimingSystem", 
    "IS_CGF_DUMP", 
    "IS_EDITOR", 
    "IsHighlighted", 
    "IsHoveredComponent", 
    "KillCamVisualEffectComponentSystem", 
    "LobbyFlashMarker", 
    "LobbyFlashMarkerVisibility", 
    "LobbyMarkersSystem", 
    "LobbyMarkersVisibilitySystem", 
    "LobbyModule", 
    "MapZoneSystem", 
    "NozzleActivationSyncComponent", 
    "NozzleController", 
    "NozzleControllerComponentSystem", 
    "OnPlayerInZoneSystem", 
    "OpenBrowserOnClickComponent", 
    "PersonalMissionsSelectionComponent", 
    "PetModule", 
    "PetPlaceComponent", 
    "PetPrefabSystem", 
    "PostBattleBoardComponent", 
    "PostBattleModule", 
    "PostBattleSystem", 
    "PowerModeActiveProgressLayers", 
    "PowerModeMechanicSystem", 
    "PowerModeRTPCComponent", 
    "RTPCComponentSystem", 
    "RandomEventZoneUINotification", 
    "RechargeableNitroMechanicSystem", 
    "RechargeableNitroRTPCComponent", 
    "RocketAccelerationStateListener", 
    "RocketAccelerationSystem", 
    "RocketAccelerationTerrainEffect", 
    "SERVER_TICK_LENGTH", 
    "SelectionComponent", 
    "SequenceNetworkSyncSystem", 
    "SerialNumberComponent", 
    "SerialNumberComponentSystem", 
    "SerialNumberSwitcher", 
    "ShotColorTransmissionComponent", 
    "ShotReceiverSystem", 
    "ShotsReceiver", 
    "SiegeEffectsController", 
    "SoundOnDeathComponent", 
    "SoundOnShotComponent", 
    "StagedJetBoostersComponentSystem", 
    "StateMachineNetworkSyncSystem", 
    "StatisticDisplayComponent", 
    "TargetDesignatorSoundSystem", 
    "TemperatureGunMechanicSystem", 
    "TrackedStatisticComponentSystem", 
    "TriggerVSEComponent", 
    "TriggerVisualScriptComponentsSystem", 
    "VehicleAppearanceComponent", 
    "VehicleAppearanceModule", 
    "VehicleHealthObserverSystem", 
    "VehicleNitroExhaustEffectComponent", 
    "VehicleNitroExhaustEffectComponentSystem", 
    "VehicleShadowManager", 
    "VehicleShadowSystem", 
    "VehicleStickersSystem", 
    "VehicleToCameraAlignmentComponent", 
    "VehicleToCameraAlignmentModule", 
    "VehicleToCameraAlignmentSystem", 
    "Vehicular", 
    "WeatherZoneUINotification", 
    "ZoneHint", 
    "ZoneMarker", 
    "absolute_import", 
    "bonusCapsPredicate", 
    "cgf_components", 
    "clientWorldsPredicate", 
    "registerModule"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.AcceleratorStatusTrackerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "target", 
    "type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "Activated", 
    "BoosterAccess", 
    "Deactivated", 
    "Iterate", 
    "Reactions", 
    "_AcceleratorStatusTrackerComponentSystem__update", 
    "commonUpdate", 
    "onAdded", 
    "onProcess", 
    "onRemoved", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem._AcceleratorStatusTrackerComponentSystem__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tracker, status, flag, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem.commonUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem.onAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, tracker, boosterAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem.onProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tracker, boosterAccess, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem.onRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tracker, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem.periodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.ArenaCameraSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CameraActivated", 
    "CameraDeactivated", 
    "Reactions", 
    "getCameraTransform", 
    "onCameraAdded", 
    "onCameraRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Battle Logic, Camera and View, Entities and Components, Equipment and Consumables

### cgf_components.cgf_client_module.ArenaCameraSystem.getCameraTransform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ArenaCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Entities and Components, Equipment and Consumables

### cgf_components.cgf_client_module.ArenaCameraSystem.onCameraAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraComponent, transformComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ArenaCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Entities and Components, Equipment and Consumables

### cgf_components.cgf_client_module.ArenaCameraSystem.onCameraRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ArenaCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Entities and Components, Equipment and Consumables

### cgf_components.cgf_client_module.ArenaCameraSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ArenaCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Entities and Components, Equipment and Consumables

### cgf_components.cgf_client_module.ArmorInspectorComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ArmorInspectorSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "HangarVehicleAccess", 
    "InspectorActivated", 
    "InspectorDeactivated", 
    "Reactions", 
    "_clientColorSettingsChanged", 
    "_registerAttachmentsUpdates", 
    "_retryPending", 
    "_setSettings", 
    "_settingsCore", 
    "_show", 
    "_showImpl", 
    "_unregisterAttachmentsUpdates", 
    "onAdded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ArmorInspectorSystem._clientColorSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ArmorInspectorSystem"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ArmorInspectorSystem._registerAttachmentsUpdates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, armorInspector, gameObject, tierModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ArmorInspectorSystem"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ArmorInspectorSystem._retryPending

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ArmorInspectorSystem"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ArmorInspectorSystem._setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ArmorInspectorSystem"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ArmorInspectorSystem._show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, gameObject, tierModel, showProbability, withFade)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ArmorInspectorSystem"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ArmorInspectorSystem._showImpl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, gameObject, tierModel, showProbability, withFade)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ArmorInspectorSystem"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ArmorInspectorSystem._unregisterAttachmentsUpdates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ArmorInspectorSystem"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ArmorInspectorSystem.onAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, armorInspector, vehicleAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ArmorInspectorSystem"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ArmorInspectorSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ArmorInspectorSystem"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ArmorInspectorSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ArmorInspectorSystem"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ArmorInspectorSystem.onRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ArmorInspectorSystem"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ArmorInspectorSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ArmorInspectorSystem"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ArtilleryFortColorComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "colorComponent", 
    "domain", 
    "editorTitle", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.AssemblingStagesComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "cape", 
    "category", 
    "domain", 
    "editorTitle", 
    "stage_0", 
    "stage_0_fade", 
    "stage_1", 
    "stage_10", 
    "stage_10_fade", 
    "stage_11", 
    "stage_11_fade", 
    "stage_12", 
    "stage_12_fade", 
    "stage_13", 
    "stage_13_fade", 
    "stage_14", 
    "stage_14_fade", 
    "stage_15", 
    "stage_15_fade", 
    "stage_1_fade", 
    "stage_2", 
    "stage_2_fade", 
    "stage_3", 
    "stage_3_fade", 
    "stage_4", 
    "stage_4_fade", 
    "stage_5", 
    "stage_5_fade", 
    "stage_6", 
    "stage_6_fade", 
    "stage_7", 
    "stage_7_fade", 
    "stage_8", 
    "stage_8_fade", 
    "stage_9", 
    "stage_9_fade", 
    "support"
  ], 
  "bases": [
    "cgf_components.pm30_hangar_components.Stages"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "Reactions", 
    "VehicleAccess", 
    "WatcherActivated", 
    "WatcherDeactivated", 
    "WatcherRemoved", 
    "_activate", 
    "_deactivate", 
    "_onActivated", 
    "_shouldBeActive", 
    "_updateHierarchy", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem._activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem._deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem._onActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, component, vehAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem._shouldBeActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (attachedVehicle, currentVehicle, activeFor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem._updateHierarchy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, vehGO, activeFor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.BustleFeedVariableStorageCachingSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "Activated", 
    "Deactivated", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.BustleFeedVariableStorageCachingSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.BustleFeedVariableStorageCachingSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ChangeModelAccess", 
    "ChangeModelActivated", 
    "ChangeModelDeactivated", 
    "ModelAccess", 
    "Reactions", 
    "_clientColorSettingsChanged", 
    "_settingsCore", 
    "onAdded", 
    "onRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem._clientColorSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem.onAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, component, modelAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem.onRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ChangeModelOnDeathComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "delay", 
    "domain", 
    "editorTitle", 
    "group", 
    "modelPath"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ClickSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ClickIterate", 
    "Reactions", 
    "_hangarSpace", 
    "_onMouseDown", 
    "_onMouseUp", 
    "onMappingLoaded", 
    "onMappingUnloaded"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.ClickSystem._onMouseDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ClickSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Controls and Input

### cgf_components.cgf_client_module.ClickSystem._onMouseUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ClickSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Controls and Input

### cgf_components.cgf_client_module.ClickSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ClickSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.ClickSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ClickSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.ClientAbilitiesModule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "components", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ClientCommonModule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "components", 
    "desc", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ClientKillCamModule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "components", 
    "desc", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ClientSelectableComponentsSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BrowserActivated", 
    "BrowserDeactivated", 
    "Reactions", 
    "handleOpenBrowserOnClickAdded", 
    "handleOpenBrowserOnClickRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.ClientSelectableComponentsSystem.handleOpenBrowserOnClickAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, openBrowserOnClickComponent, selectionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ClientSelectableComponentsSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.ClientSelectableComponentsSystem.handleOpenBrowserOnClickRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, openBrowserOnClickComponent, selectionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ClientSelectableComponentsSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.ClientSelectableComponentsSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ClientSelectableComponentsSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.ClientUiModule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "components", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ClientVehicleAbilitiesModule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "components", 
    "desc", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### cgf_components.cgf_client_module.ColorComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "color", 
    "colorParamName", 
    "domain", 
    "editorTitle", 
    "group", 
    "model"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CombatMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "areaRadius", 
    "disappearanceRadius", 
    "distanceFieldColor", 
    "domain", 
    "editorTitle", 
    "group", 
    "offset", 
    "reverseDisappearing", 
    "shape"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CombatMarkerSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "MarkerActivated", 
    "MarkerDeactivated", 
    "Reactions", 
    "_CombatMarkerSystem__guiSessionProvider", 
    "onAddedMarker", 
    "onRemovedMarker", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CombatMarkerSystem.onAddedMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, combatMarker, transform)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CombatMarkerSystem"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CombatMarkerSystem.onRemovedMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, combatMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CombatMarkerSystem"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CombatMarkerSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CombatMarkerSystem"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "Activate", 
    "Create", 
    "Deactivate", 
    "Reactions", 
    "Remove", 
    "_CommonTankAppearanceActivateSystem__activateAppearance", 
    "_CommonTankAppearanceActivateSystem__deactivateAppearance", 
    "_CommonTankAppearanceActivateSystem__destroyAppearance", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem._CommonTankAppearanceActivateSystem__activateAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reactions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem._CommonTankAppearanceActivateSystem__deactivateAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reactions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem._CommonTankAppearanceActivateSystem__destroyAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reactions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Entities and Components, Equipment and Consumables

### cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CommonTankAppearanceUpdateSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "Reactions", 
    "UpdateIterate", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CommonTankAppearanceUpdateSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CommonTankAppearanceUpdateSystem"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CompoundAppearanceDirtUpdateSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "Reactions", 
    "UpdateIterate", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CompoundAppearanceDirtUpdateSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CompoundAppearanceDirtUpdateSystem"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CrashedTracksController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_CrashedTracksController__applyVisibilityMask", 
    "_CrashedTracksController__getEmptyTrackStates", 
    "_CrashedTracksController__hasCrashedTracks", 
    "_CrashedTracksController__isBrokenButDebris", 
    "_CrashedTracksController__loadModel", 
    "_CrashedTracksController__onModelLoaded", 
    "_CrashedTracksController__reset", 
    "_CrashedTracksController__resetBrokenTracks", 
    "_CrashedTracksController__setCrashedTrack", 
    "_CrashedTracksController__setupTrackAssembler", 
    "_CrashedTracksController__setupTracksHiding", 
    "activate", 
    "addCrashedTrack", 
    "deactivate", 
    "delCrashedTrack", 
    "destroy", 
    "domain", 
    "getPairsCnt", 
    "getTrackStates", 
    "hasDebris", 
    "isLeftTrackBroken", 
    "isRightTrackBroken", 
    "receiveShotImpulse", 
    "setVehicle", 
    "setVisible", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__applyVisibilityMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Detection and Visibility, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__getEmptyTrackStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pairsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__hasCrashedTracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__isBrokenButDebris

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, side, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__loadModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, trackAssembler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__onModelLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resources)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__resetBrokenTracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__setCrashedTrack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeft, pairIndex, isBroken, hitPoint, isDebris)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__setupTrackAssembler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__setupTracksHiding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.cgf_client_module.CrashedTracksController.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.cgf_client_module.CrashedTracksController.addCrashedTrack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.cgf_client_module.CrashedTracksController.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.cgf_client_module.CrashedTracksController.delCrashedTrack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeft, pairIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.cgf_client_module.CrashedTracksController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Damage and Destruction, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CrashedTracksController.getPairsCnt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.cgf_client_module.CrashedTracksController.getTrackStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.cgf_client_module.CrashedTracksController.hasDebris

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeft, pairIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.cgf_client_module.CrashedTracksController.isLeftTrackBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.cgf_client_module.CrashedTracksController.isRightTrackBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.cgf_client_module.CrashedTracksController.receiveShotImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, direction, impulse)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.cgf_client_module.CrashedTracksController.setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### cgf_components.cgf_client_module.CrashedTracksController.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visibilityMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.cgf_client_module.CrashedTracksSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "Activate", 
    "Deactivate", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.CrashedTracksSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrashedTracksSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.CrestMovingEffectsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing", 
    "onStateTransition", 
    "soundMoveDown", 
    "soundMoveUp", 
    "soundStopDown", 
    "soundStopUp"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CrestMovingEffectsComponent.onMechanicComponentCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrestMovingEffectsComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CrestMovingEffectsComponent.onMechanicComponentReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrestMovingEffectsComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CrestMovingEffectsComponent.onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrestMovingEffectsComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CrestMovingEffectsSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "EffectsActivated", 
    "EffectsDeactivated", 
    "Reactions", 
    "_CrestMovingEffectsSystem__onStateChanged", 
    "_CrestMovingEffectsSystem__startMoving", 
    "_CrestMovingEffectsSystem__stopActiveSound", 
    "update"
  ], 
  "bases": [
    "CGF.System", 
    "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CrestMovingEffectsSystem._CrestMovingEffectsSystem__onStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectsComponent, previousState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrestMovingEffectsSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CrestMovingEffectsSystem._CrestMovingEffectsSystem__startMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectsComponent, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrestMovingEffectsSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CrestMovingEffectsSystem._CrestMovingEffectsSystem__stopActiveSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectsComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrestMovingEffectsSystem"
}

**Additional Topics:** Sound and Audio, Visual Effects, Entities and Components, Equipment and Consumables

### cgf_components.cgf_client_module.CrestMovingEffectsSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CrestMovingEffectsSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CustomEffectManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_CustomEffectManager__correctWaterNodes", 
    "_CustomEffectManager__createChassisCenterNodes", 
    "_CustomEffectManager__getScrollParams", 
    "_DRAW_ORDER_IDX", 
    "_LEFT_TRACK", 
    "_RIGHT_TRACK", 
    "activate", 
    "deactivate", 
    "destroy", 
    "disableDefaultSelectors", 
    "disableSelectors", 
    "domain", 
    "enable", 
    "enableSelectors", 
    "getParameter", 
    "onGearUp", 
    "remapNode", 
    "scheduleResetForEffect", 
    "setVehicle", 
    "setWheelsData", 
    "update", 
    "userVisible", 
    "variables", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CustomEffectManager._CustomEffectManager__correctWaterNodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, waterSensor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CustomEffectManager._CustomEffectManager__createChassisCenterNodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CustomEffectManager._CustomEffectManager__getScrollParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (trackScrolldelta, hasContact, matKindsUnderTrack, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CustomEffectManager.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CustomEffectManager.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CustomEffectManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, Equipment and Consumables

### cgf_components.cgf_client_module.CustomEffectManager.disableDefaultSelectors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, disableChassis, disableHull)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CustomEffectManager.disableSelectors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CustomEffectManager.enable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CustomEffectManager.enableSelectors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CustomEffectManager.getParameter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CustomEffectManager.onGearUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CustomEffectManager.remapNode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CustomEffectManager.scheduleResetForEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, varName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CustomEffectManager.setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CustomEffectManager.setWheelsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor, wheelsAnimator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CustomEffectManager.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wheelsAnimator, engineState, waterSensor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.CustomEffectManager.variables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.cgf_client_module.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.DestructibleEntityStatesSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "Activate", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.DestructibleEntityStatesSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.DestructibleEntityStatesSystem"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.HAS_DEV_RESOURCES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.HangarCameraModule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.HangarOperationsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "getOperationObject", 
    "operation10", 
    "operation11", 
    "operation8", 
    "operation9"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.cgf_client_module.HangarOperationsComponent.getOperationObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.HangarOperationsComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.cgf_client_module.HangarOperationsModule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "components", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.cgf_client_module.HangarSelectionModule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "components", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.cgf_client_module.HighlightComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "color", 
    "colorIndex", 
    "domain", 
    "drawerMode", 
    "editorTitle", 
    "group", 
    "groupName", 
    "overridenHighlightModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.HoverGroupSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "HoverGroupTrackerAccess", 
    "HoverSoundActivated", 
    "HoverSoundDeactivated", 
    "HoverableActivated", 
    "HoverableDeactivated", 
    "Reactions", 
    "onHoverAdded", 
    "onHoverRemoved", 
    "onHoverSoundAdded", 
    "onHoverSoundRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.HoverGroupSystem.onHoverAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hoverableComponent, gameObject, hoverGroupTrackerAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.HoverGroupSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.HoverGroupSystem.onHoverRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hoverableComponent, gameObject, hoverGroupTrackerAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.HoverGroupSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.HoverGroupSystem.onHoverSoundAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hoverSound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.HoverGroupSystem"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.HoverGroupSystem.onHoverSoundRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hoverSound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.HoverGroupSystem"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.HoverGroupSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.HoverGroupSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.HoverSoundComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "hoverAddingSound", 
    "hoverRemovingSound"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.HoverSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CameraCollideAccess", 
    "HoverAccess", 
    "HoverIterate", 
    "HoveredActivated", 
    "HoveredDeactivated", 
    "Reactions", 
    "SelectionAccess", 
    "SelectionDeactivated", 
    "_HoverSystem__getGameObjectUnderCursor", 
    "_MAX_PICK_RAY_LEN", 
    "_hangarSpace", 
    "onIsHoveredAdded", 
    "onIsHoveredRemoved", 
    "onIsSelectableRemoved", 
    "tick", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.HoverSystem._HoverSystem__getGameObjectUnderCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.HoverSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.HoverSystem.onIsHoveredAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vseComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.HoverSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.HoverSystem.onIsHoveredRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vseComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.HoverSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.HoverSystem.onIsSelectableRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, hoverAccess, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.HoverSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.HoverSystem.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queue, hoverAccess, hoverStateChanged)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.HoverSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.HoverSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.HoverSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.HullAimingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "deactivate", 
    "destroy", 
    "domain", 
    "onSiegeStateChanged", 
    "setData", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Aiming and Accuracy, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.HullAimingController.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.HullAimingController"
}

**Additional Topics:** Entities and Components, Aiming and Accuracy, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.HullAimingController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.HullAimingController"
}

**Additional Topics:** Entities and Components, Aiming and Accuracy, Damage and Destruction, Equipment and Consumables

### cgf_components.cgf_client_module.HullAimingController.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.HullAimingController"
}

**Additional Topics:** Entities and Components, Aiming and Accuracy, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.HullAimingController.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleFilter, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.HullAimingController"
}

**Additional Topics:** Entities and Components, Aiming and Accuracy, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.HullAimingSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AimingDeactivated", 
    "Reactions", 
    "_HullAimingSystem__deactivateAiming", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.HullAimingSystem._HullAimingSystem__deactivateAiming

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aimingComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.HullAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.HullAimingSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.HullAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.IS_CGF_DUMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.IsHoveredComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.KillCamVisualEffectComponentSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "HighlightActivated", 
    "HighlightDeactivated", 
    "ImpactZoneActivated", 
    "ModelAccess", 
    "Reactions", 
    "_KillCamVisualEffectComponentSystem__settingsCore", 
    "_KillCamVisualEffectComponentSystem__triggerReaction", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.KillCamVisualEffectComponentSystem._KillCamVisualEffectComponentSystem__triggerReaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.KillCamVisualEffectComponentSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.KillCamVisualEffectComponentSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.KillCamVisualEffectComponentSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.LobbyFlashMarkerVisibility

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "heroTankMarkerGO", 
    "mainTankMarkerGO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Detection and Visibility, Entities and Components, Equipment and Consumables

### cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "Reactions", 
    "VisibilityAccess", 
    "VisibilityActivated", 
    "VisibilityDeactivated", 
    "_LobbyMarkersVisibilitySystem__activateMarkerFromHeroTank", 
    "_LobbyMarkersVisibilitySystem__activateMarkerFromNonHeroTank", 
    "_LobbyMarkersVisibilitySystem__onHeroTankAction", 
    "handleVisibilityAdded", 
    "handleVisibilityRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem._LobbyMarkersVisibilitySystem__activateMarkerFromHeroTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (component, gameObjectManager)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem._LobbyMarkersVisibilitySystem__activateMarkerFromNonHeroTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (component, gameObjectManager)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem._LobbyMarkersVisibilitySystem__onHeroTankAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem.handleVisibilityAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, lobbyFlashMarkerVisibility)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem.handleVisibilityRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.LobbyModule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "components", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.MapZoneSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "AreaTriggerAccess", 
    "MinimapChangerAccess", 
    "MinimapChangerActivated", 
    "MinimapChangerDeactivated", 
    "RandomEventUIAndTimerActivated", 
    "RandomEventUINotificationsAccess", 
    "RandomEventUINotificationsActivated", 
    "RandomEventUINotificationsDeactivated", 
    "RandomEventUINotificationsIterate", 
    "Reactions", 
    "VehicleAccess", 
    "WeatherUINotificationsAccess", 
    "WeatherUINotificationsActivated", 
    "WeatherUINotificationsDeactivated", 
    "WeatherUINotificationsIterate", 
    "ZoneHintsAccess", 
    "ZoneHintsActivated", 
    "ZoneHintsDeactivated", 
    "ZoneHintsIterate", 
    "ZoneMarkerAccess", 
    "ZoneMarkerActivated", 
    "ZoneMarkerAndTimerActivated", 
    "ZoneMarkerDeactivated", 
    "ZoneMarkerIterate", 
    "_MapZoneSystem__guiSessionProvider", 
    "_MapZoneSystem__onAvatarReady", 
    "_MapZoneSystem__onEnterRandomEventZone", 
    "_MapZoneSystem__onEnterWeatherZone", 
    "_MapZoneSystem__onEnterZone", 
    "_MapZoneSystem__onEnterZoneHint", 
    "_MapZoneSystem__onExitRandomEventZone", 
    "_MapZoneSystem__onExitWeatherZone", 
    "_MapZoneSystem__onExitZone", 
    "_MapZoneSystem__onExitZoneHint", 
    "_MapZoneSystem__onVehicleChanged", 
    "_MapZoneSystem__onVehicleLeaveWorld", 
    "_MapZoneSystem__subscribeTrigger", 
    "_MapZoneSystem__subscribeVehicleChanges", 
    "_MapZoneSystem__unsubscribeTrigger", 
    "_MapZoneSystem__unsubscribeVehicleChanges", 
    "commonUpdate", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onEnterRandomEventZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneNotification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onEnterWeatherZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneNotification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onEnterZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, enterCallback, zoneAccessType, who, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onEnterZoneHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneHint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onExitRandomEventZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneNotification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onExitWeatherZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneNotification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onExitZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, exitCallback, zoneAccessType, who, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onExitZoneHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneHint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onVehicleLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__subscribeTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, zone, zoneAccessType, triggerAccess, enterCallback, exitCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__subscribeVehicleChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__unsubscribeTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone, triggerAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__unsubscribeVehicleChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.cgf_client_module.MapZoneSystem.commonUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.MapZoneSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.MapZoneSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.MapZoneSystem.periodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.MapZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.NozzleControllerComponentSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "Activated", 
    "BoosterAccess", 
    "Deactivated", 
    "NozzleActivated", 
    "NozzleControllerAccess", 
    "NozzleDeactivated", 
    "Reactions", 
    "onAddedNozzle", 
    "onAddedSync", 
    "onRemovedNozzle", 
    "onRemovedSync", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.NozzleControllerComponentSystem.onAddedNozzle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, nozzle, queue, boosterAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.NozzleControllerComponentSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.NozzleControllerComponentSystem.onAddedSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, sync, activator, boosterAccess, nozzleAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.NozzleControllerComponentSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.NozzleControllerComponentSystem.onRemovedNozzle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nozzle, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.NozzleControllerComponentSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.NozzleControllerComponentSystem.onRemovedSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sync, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.NozzleControllerComponentSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.NozzleControllerComponentSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.NozzleControllerComponentSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.OnPlayerInZoneSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "PlayerZoneAccess", 
    "PlayerZoneActivated", 
    "PlayerZoneDeactivated", 
    "Reactions", 
    "VehicleAccess", 
    "_OnPlayerInZoneSystem__onAvatarReady", 
    "_OnPlayerInZoneSystem__onAvatarVehicleChanged", 
    "_OnPlayerInZoneSystem__onEnterReaction", 
    "_OnPlayerInZoneSystem__onExitReaction", 
    "_OnPlayerInZoneSystem__onPrefabLoaded", 
    "_OnPlayerInZoneSystem__onVehicleLeaveWorld", 
    "_OnPlayerInZoneSystem__removeActivePrefab", 
    "_OnPlayerInZoneSystem__updatePlayerPrefab", 
    "onAdded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.OnPlayerInZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onAvatarVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.OnPlayerInZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onEnterReaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, who, where)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.OnPlayerInZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onExitReaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, who, where)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.OnPlayerInZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onPrefabLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId, prefabPath, objects, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.OnPlayerInZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onVehicleLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.OnPlayerInZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__removeActivePrefab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.OnPlayerInZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__updatePlayerPrefab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.OnPlayerInZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.OnPlayerInZoneSystem.onAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, trigger)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.OnPlayerInZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.OnPlayerInZoneSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.OnPlayerInZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.OnPlayerInZoneSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.OnPlayerInZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.OnPlayerInZoneSystem.onRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, trigger)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.OnPlayerInZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.OnPlayerInZoneSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.OnPlayerInZoneSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.OpenBrowserOnClickComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_OpenBrowserOnClickComponent__openBrowser", 
    "doAction", 
    "domain", 
    "editorTitle", 
    "urlProvider"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.OpenBrowserOnClickComponent._OpenBrowserOnClickComponent__openBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.OpenBrowserOnClickComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.OpenBrowserOnClickComponent.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.OpenBrowserOnClickComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.PersonalMissionsSelectionComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.PetPlaceComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "names", 
    "placeName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.PetPrefabSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "PlaceIterate", 
    "PlacementActivated", 
    "Reactions", 
    "_PetPrefabSystem__onServerSettingsChanged", 
    "_activePet", 
    "_createPet", 
    "_loadingPet", 
    "_onPrefabLoaded", 
    "_removePet", 
    "_setRTPC", 
    "lobbyContext", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onUpdatePetPlace", 
    "petController", 
    "update", 
    "updateActivePet"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.PetPrefabSystem._PetPrefabSystem__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.PetPrefabSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.PetPrefabSystem._createPet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefabPath, placeGO, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.PetPrefabSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.PetPrefabSystem._onPrefabLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadingPet, petID, objects, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.PetPrefabSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.PetPrefabSystem._removePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.PetPrefabSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.PetPrefabSystem._setRTPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.PetPrefabSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.PetPrefabSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.PetPrefabSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.PetPrefabSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.PetPrefabSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.PetPrefabSystem.onUpdatePetPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petPlaceName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.PetPrefabSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.PetPrefabSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.PetPrefabSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.PetPrefabSystem.updateActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.PetPrefabSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.PostBattleBoardComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "serialName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.PostBattleModule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "components", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.PostBattleSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "PostBattleActivated", 
    "PostBattleIterate", 
    "Reactions", 
    "applyArenaImage", 
    "onAdded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.PostBattleSystem.applyArenaImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapImageName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.PostBattleSystem"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.PostBattleSystem.onAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dynamicComp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.PostBattleSystem"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.PostBattleSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.PostBattleSystem"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.PowerModeActiveProgressLayers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "layerNamePattern", 
    "points", 
    "transitionTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.RandomEventZoneUINotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "isActive", 
    "trigger", 
    "zoneType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.cgf_client_module.RandomEventZoneUINotification.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.RandomEventZoneUINotification"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.cgf_client_module.RechargeableNitroMechanicSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "NitroActivated", 
    "NitroControllerAccess", 
    "NitroDeactivated", 
    "NitroIterate", 
    "Reactions", 
    "_RechargeableNitroMechanicSystem__getRechargeableNitroActiveProgress", 
    "_RechargeableNitroMechanicSystem__setRechargeableNitroRTPC", 
    "commonUpdate", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.RechargeableNitroMechanicSystem._RechargeableNitroMechanicSystem__getRechargeableNitroActiveProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rechargeableNitroControllerGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.RechargeableNitroMechanicSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.RechargeableNitroMechanicSystem._RechargeableNitroMechanicSystem__setRechargeableNitroRTPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rechargeableNitroRTPCComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.RechargeableNitroMechanicSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.RechargeableNitroMechanicSystem.commonUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.RechargeableNitroMechanicSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.RechargeableNitroMechanicSystem.periodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.RechargeableNitroMechanicSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.RechargeableNitroRTPCComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "RTPCName", 
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.SERVER_TICK_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### cgf_components.cgf_client_module.SerialNumberComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "counterValue", 
    "decalComponent", 
    "decalCount", 
    "domain", 
    "editorTitle", 
    "splitNumber"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.SerialNumberComponentSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DEFAULT_NUMBER", 
    "DecalAccess", 
    "EntityGOSyncAccess", 
    "NumberActivated", 
    "Reactions", 
    "SwitcherActivated", 
    "_SerialNumberComponentSystem__getSerialNumberValue", 
    "_SerialNumberComponentSystem__getVehicle", 
    "_SerialNumberComponentSystem__onLoaded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.SerialNumberComponentSystem._SerialNumberComponentSystem__getSerialNumberValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.SerialNumberComponentSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.SerialNumberComponentSystem._SerialNumberComponentSystem__getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.SerialNumberComponentSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.SerialNumberComponentSystem._SerialNumberComponentSystem__onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, counterValue, root, _, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.SerialNumberComponentSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.SerialNumberComponentSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.SerialNumberComponentSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.ShotsReceiver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "editorTitle", 
    "receiveShot"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.ShotsReceiver.receiveShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitPoint, hitDir, speed, normal, shotID, effectIndex, prefabEffectIndex, shellType, shellCaliber, matKind, damagedDestructibles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ShotsReceiver"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.SiegeEffectsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "SIEGE_IMPULSE", 
    "SIEGE_PROGRESS_NAME", 
    "SIEGE_START_NAME", 
    "_SiegeEffectsController__shake", 
    "destroy", 
    "domain", 
    "onSiegeStateChanged", 
    "tick", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.SiegeEffectsController._SiegeEffectsController__shake

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.SiegeEffectsController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.SiegeEffectsController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.SiegeEffectsController"
}

**Additional Topics:** Entities and Components, Damage and Destruction, Visual Effects, Equipment and Consumables

### cgf_components.cgf_client_module.SiegeEffectsController.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.SiegeEffectsController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.SiegeEffectsController.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.SiegeEffectsController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.StagedJetBoostersComponentSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "Activated", 
    "Deactivated", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.StagedJetBoostersComponentSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.StagedJetBoostersComponentSystem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.StatisticDisplayComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "delayList", 
    "domain", 
    "editorTitle", 
    "trackedStatistic"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.TargetDesignatorSoundSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "Reactions", 
    "_SOUND3D_SPOTTED_VEHICLE_HIT", 
    "_SOUND3D_UNSPOTTED_VEHICLE_HIT", 
    "_SOUND_SPOTTED_VEHICLE_HIT_PC", 
    "_SOUND_UNSPOTTED_VEHICLE_HIT_PC", 
    "_STATE_VEHICLE_HIT_PC_GROUP", 
    "_STATE_VEHICLE_HIT_PC_GROUP_OFF", 
    "_STATE_VEHICLE_HIT_PC_GROUP_ON", 
    "_TargetDesignatorSoundSystem__isEnemyVehicle", 
    "_TargetDesignatorSoundSystem__onSpottingIndicatorAction", 
    "_TargetDesignatorSoundSystem__onStaticMarkerAdded", 
    "_TargetDesignatorSoundSystem__onVehicleFeedbackReceived", 
    "_TargetDesignatorSoundSystem__onVehiclePassengerUpdate", 
    "_TargetDesignatorSoundSystem__onVehiclePassengerUpdating", 
    "_TargetDesignatorSoundSystem__play3DSound", 
    "_TargetDesignatorSoundSystem__playGlobalSound", 
    "_TargetDesignatorSoundSystem__sessionProvider", 
    "_TargetDesignatorSoundSystem__setGlobalState", 
    "onMappingLoaded", 
    "onMappingUnloaded"
  ], 
  "bases": [
    "CGF.System", 
    "gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__isEnemyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.TargetDesignatorSoundSystem"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onSpottingIndicatorAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, detectionType, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.TargetDesignatorSoundSystem"
}

**Additional Topics:** Sound and Audio, Detection and Visibility, Entities and Components, Equipment and Consumables

### cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onStaticMarkerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, __, position, locationMarkerSubtype, *___)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.TargetDesignatorSoundSystem"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, vehicleID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.TargetDesignatorSoundSystem"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onVehiclePassengerUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.TargetDesignatorSoundSystem"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onVehiclePassengerUpdating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.TargetDesignatorSoundSystem"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__play3DSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.TargetDesignatorSoundSystem"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__playGlobalSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.TargetDesignatorSoundSystem"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__setGlobalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, stateGroup, stateName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.TargetDesignatorSoundSystem"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.TargetDesignatorSoundSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.TargetDesignatorSoundSystem"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.TargetDesignatorSoundSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.TargetDesignatorSoundSystem"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.TemperatureGunMechanicSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "Reactions", 
    "TemperatureControllerAccess", 
    "TemperatureGunActivated", 
    "TemperatureGunDeactivated", 
    "TemperatureGunIterate", 
    "_TemperatureGunMechanicSystem__getTemperatureGunProgress", 
    "_TemperatureGunMechanicSystem__resolveController", 
    "_TemperatureGunMechanicSystem__setGunTemperature", 
    "commonUpdate", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.TemperatureGunMechanicSystem._TemperatureGunMechanicSystem__getTemperatureGunProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.TemperatureGunMechanicSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.TemperatureGunMechanicSystem._TemperatureGunMechanicSystem__resolveController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rtpc, go, controllerAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.TemperatureGunMechanicSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.TemperatureGunMechanicSystem._TemperatureGunMechanicSystem__setGunTemperature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rtpc, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.TemperatureGunMechanicSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.TemperatureGunMechanicSystem.commonUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.TemperatureGunMechanicSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.TemperatureGunMechanicSystem.periodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.TemperatureGunMechanicSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.TrackedStatisticComponentSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AnimatorAccess", 
    "Reactions", 
    "StatisticActivated", 
    "StatisticsIterate", 
    "StatisticsUpdateIterate", 
    "_TrackedStatisticComponentSystem__availableStats", 
    "_TrackedStatisticComponentSystem__hangarSpace", 
    "_TrackedStatisticComponentSystem__hangarUpdate", 
    "_TrackedStatisticComponentSystem__inBattleUpdate", 
    "_TrackedStatisticComponentSystem__onAvatarReady", 
    "_TrackedStatisticComponentSystem__onDossierResync", 
    "_TrackedStatisticComponentSystem__onVehicleStatisticsUpdate", 
    "_TrackedStatisticComponentSystem__sessionProvider", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "update", 
    "updateCounterValue"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__hangarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statisticDisplay, vehicle, decalComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.TrackedStatisticComponentSystem"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__inBattleUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.TrackedStatisticComponentSystem"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### cgf_components.cgf_client_module.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.TrackedStatisticComponentSystem"
}

**Additional Topics:** Entities and Components, Statistics and Analytics, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__onDossierResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.TrackedStatisticComponentSystem"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__onVehicleStatisticsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.TrackedStatisticComponentSystem"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.TrackedStatisticComponentSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.TrackedStatisticComponentSystem"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.TrackedStatisticComponentSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.TrackedStatisticComponentSystem"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.TrackedStatisticComponentSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.TrackedStatisticComponentSystem"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.TrackedStatisticComponentSystem.updateCounterValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.TrackedStatisticComponentSystem"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.TriggerVSEComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "eventName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.TriggerVisualScriptComponentsSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "Reactions", 
    "TriggerActivated", 
    "TriggerDeactivated", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.TriggerVisualScriptComponentsSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.TriggerVisualScriptComponentsSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.VehicleAppearanceComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "domain", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Vehicle Customization, Entities and Components, Equipment and Consumables

### cgf_components.cgf_client_module.VehicleAppearanceModule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "components", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Vehicle Customization, Entities and Components, Equipment and Consumables

### cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "category", 
    "clear", 
    "destroy", 
    "domain", 
    "editorTitle", 
    "effect", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, Equipment and Consumables

### cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehGO, effectMgrGo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "EffectMgrAccess", 
    "NitroActivated", 
    "NitroDeactivated", 
    "NitroRemoved", 
    "Reactions", 
    "VehicleVarAccess", 
    "_changeAppliedNitroCount", 
    "_isVehicleValid", 
    "_onNitroActivated", 
    "_onNitroDeactivated", 
    "_setNitroEffect", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem._changeAppliedNitroCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehGo, varStorage, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem._isVehicleValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem._onNitroActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, component, vehVarAccess, effectMgrAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem._onNitroDeactivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, component, vehVarAccess, effectMgrAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem._setNitroEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (effectMgr, nitro)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.VehicleShadowManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "activate", 
    "changeCameraMode", 
    "changePlayerTarget", 
    "deactivate", 
    "domain", 
    "reattachCompoundModel", 
    "registerCompoundModel", 
    "unregisterCompoundModel", 
    "updatePlayerTarget", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### cgf_components.cgf_client_module.VehicleShadowManager.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleShadowManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### cgf_components.cgf_client_module.VehicleShadowManager.changeCameraMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleShadowManager"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Entities and Components, Equipment and Consumables

### cgf_components.cgf_client_module.VehicleShadowManager.changePlayerTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStatic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleShadowManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### cgf_components.cgf_client_module.VehicleShadowManager.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleShadowManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### cgf_components.cgf_client_module.VehicleShadowManager.reattachCompoundModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, oldCompoundModel, newCompoundModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleShadowManager"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.VehicleShadowManager.registerCompoundModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compoundModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleShadowManager"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.VehicleShadowManager.unregisterCompoundModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compoundModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleShadowManager"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.VehicleShadowManager.updatePlayerTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compoundModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleShadowManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### cgf_components.cgf_client_module.VehicleShadowSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ManagerActivated", 
    "ManagerDeactivated", 
    "Reactions", 
    "_VehicleShadowSystem__activateManager", 
    "_VehicleShadowSystem__deactivateManager", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.VehicleShadowSystem._VehicleShadowSystem__activateManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, manager)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleShadowSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.VehicleShadowSystem._VehicleShadowSystem__deactivateManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, manager)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleShadowSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.VehicleShadowSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleShadowSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.cgf_client_module.VehicleToCameraAlignmentComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "serialName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.VehicleToCameraAlignmentModule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "components", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "Reactions", 
    "Veh2CamAlignmentActivate", 
    "Veh2CamAlignmentIterate", 
    "_VehicleToCameraAlignmentSystem__alignCenters", 
    "_VehicleToCameraAlignmentSystem__getHangarVehicleCenter", 
    "_VehicleToCameraAlignmentSystem__handleResize", 
    "_VehicleToCameraAlignmentSystem__onCameraSwitched", 
    "_VehicleToCameraAlignmentSystem__projectViewportToWorld", 
    "_VehicleToCameraAlignmentSystem__waitAABBLoaded", 
    "_hangarSpace", 
    "alignCamera", 
    "getTargetPosition", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "tick", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__alignCenters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__getHangarVehicleCenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem"
}

**Additional Topics:** Hangar and Garage, Camera and View, Entities and Components, Equipment and Consumables

### cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__handleResize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__onCameraSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__projectViewportToWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewportPoint, depth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem"
}

**Additional Topics:** User Interface, Camera and View, Entities and Components, Equipment and Consumables

### cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__waitAABBLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem.alignCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem.getTargetPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.WeatherZoneUINotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "trigger", 
    "zoneType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.ZoneHint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "hintUniqName", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.cgf_client_module.ZoneMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "category", 
    "domain", 
    "duration", 
    "editorTitle", 
    "isActive", 
    "isVisibleOn3DScene", 
    "isVisibleOnMinimap", 
    "markerProgress", 
    "reduceDuration"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.cgf_client_module.ZoneMarker.duration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.cgf_client_module.ZoneMarker"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.cgf_client_module.ZoneMarker.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.cgf_client_module.ZoneMarker"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.cgf_client_module.ZoneMarker.markerProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.cgf_client_module.ZoneMarker"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.cgf_client_module.bonusCapsPredicate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (caps, spaceID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.clientWorldsPredicate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (clientWorlds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.cgf_client_module.registerModule

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- cgf_components.cgf_client_module.IsHoveredComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module - **IMPORTS** -> GpuDecals (Runtime module namespace reference)
- cgf_components.cgf_client_module.VehicleAppearanceComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.HangarOperationsModule - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.HighlightComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.ClickSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.ClickSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ClickSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.cgf_client_module.ClickSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ClickSystem._onMouseDown (Runtime class dictionary)
- cgf_components.cgf_client_module.ClickSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ClickSystem._onMouseUp (Runtime class dictionary)
- cgf_components.cgf_client_module.ClickSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ClickSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module - **IMPORTS** -> CameraComponents (Runtime module namespace reference)
- cgf_components.cgf_client_module.VehicleShadowSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.VehicleShadowSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleShadowSystem._VehicleShadowSystem__activateManager (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleShadowSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleShadowSystem._VehicleShadowSystem__deactivateManager (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleShadowSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleShadowSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.ZoneHint - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.TriggerVSEComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- cgf_components.cgf_client_module.ClientVehicleAbilitiesModule - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.HangarSelectionModule - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.TemperatureGunMechanicSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.TemperatureGunMechanicSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.TemperatureGunMechanicSystem.commonUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.TemperatureGunMechanicSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.TemperatureGunMechanicSystem.periodUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.TemperatureGunMechanicSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.TemperatureGunMechanicSystem._TemperatureGunMechanicSystem__resolveController (Runtime class dictionary)
- cgf_components.cgf_client_module.TemperatureGunMechanicSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.TemperatureGunMechanicSystem._TemperatureGunMechanicSystem__getTemperatureGunProgress (Runtime class dictionary)
- cgf_components.cgf_client_module.TemperatureGunMechanicSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.TemperatureGunMechanicSystem._TemperatureGunMechanicSystem__setGunTemperature (Runtime class dictionary)
- cgf_components.cgf_client_module.RechargeableNitroMechanicSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.RechargeableNitroMechanicSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.RechargeableNitroMechanicSystem.commonUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.RechargeableNitroMechanicSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.RechargeableNitroMechanicSystem._RechargeableNitroMechanicSystem__setRechargeableNitroRTPC (Runtime class dictionary)
- cgf_components.cgf_client_module.RechargeableNitroMechanicSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.RechargeableNitroMechanicSystem.periodUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.RechargeableNitroMechanicSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.RechargeableNitroMechanicSystem._RechargeableNitroMechanicSystem__getRechargeableNitroActiveProgress (Runtime class dictionary)
- cgf_components.cgf_client_module.ArmorInspectorSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.ArmorInspectorSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ArmorInspectorSystem._registerAttachmentsUpdates (Runtime class dictionary)
- cgf_components.cgf_client_module.ArmorInspectorSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ArmorInspectorSystem._retryPending (Runtime class dictionary)
- cgf_components.cgf_client_module.ArmorInspectorSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ArmorInspectorSystem._clientColorSettingsChanged (Runtime class dictionary)
- cgf_components.cgf_client_module.ArmorInspectorSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ArmorInspectorSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.ArmorInspectorSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ArmorInspectorSystem.onRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.ArmorInspectorSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ArmorInspectorSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.ArmorInspectorSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ArmorInspectorSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.cgf_client_module.ArmorInspectorSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ArmorInspectorSystem._show (Runtime class dictionary)
- cgf_components.cgf_client_module.ArmorInspectorSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ArmorInspectorSystem._showImpl (Runtime class dictionary)
- cgf_components.cgf_client_module.ArmorInspectorSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ArmorInspectorSystem._unregisterAttachmentsUpdates (Runtime class dictionary)
- cgf_components.cgf_client_module.ArmorInspectorSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ArmorInspectorSystem.onAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.ArmorInspectorSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ArmorInspectorSystem._setSettings (Runtime class dictionary)
- cgf_components.cgf_client_module - **IMPORTS** -> CgfStateMachine (Runtime module namespace reference)
- cgf_components.cgf_client_module.StagedJetBoostersComponentSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.StagedJetBoostersComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.StagedJetBoostersComponentSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.RandomEventZoneUINotification - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.RandomEventZoneUINotification - **DECLARES_METHOD** -> cgf_components.cgf_client_module.RandomEventZoneUINotification.isActive (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleAppearanceModule - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.cgf_client_module.ArtilleryFortColorComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.CombatMarkerSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.CombatMarkerSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CombatMarkerSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.CombatMarkerSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CombatMarkerSystem.onRemovedMarker (Runtime class dictionary)
- cgf_components.cgf_client_module.CombatMarkerSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CombatMarkerSystem.onAddedMarker (Runtime class dictionary)
- cgf_components.cgf_client_module.ClientCommonModule - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.BustleFeedVariableStorageCachingSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.BustleFeedVariableStorageCachingSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.BustleFeedVariableStorageCachingSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.PetPlaceComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.ClientSelectableComponentsSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.ClientSelectableComponentsSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ClientSelectableComponentsSystem.handleOpenBrowserOnClickRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.ClientSelectableComponentsSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ClientSelectableComponentsSystem.handleOpenBrowserOnClickAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.ClientSelectableComponentsSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ClientSelectableComponentsSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.PostBattleBoardComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- cgf_components.cgf_client_module.AssemblingStagesComponent - **INHERITS** -> cgf_components.pm30_hangar_components.Stages (Runtime class __bases__)
- cgf_components.cgf_client_module - **IMPORTS** -> cgf_components (Runtime module namespace reference)
- cgf_components.cgf_client_module.CrestMovingEffectsSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.CrestMovingEffectsSystem - **INHERITS** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher (Runtime class __bases__)
- cgf_components.cgf_client_module.CrestMovingEffectsSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrestMovingEffectsSystem._CrestMovingEffectsSystem__onStateChanged (Runtime class dictionary)
- cgf_components.cgf_client_module.CrestMovingEffectsSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrestMovingEffectsSystem._CrestMovingEffectsSystem__stopActiveSound (Runtime class dictionary)
- cgf_components.cgf_client_module.CrestMovingEffectsSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrestMovingEffectsSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.CrestMovingEffectsSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrestMovingEffectsSystem._CrestMovingEffectsSystem__startMoving (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent.clear (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent.initialize (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponent.destroy (Runtime class dictionary)
- cgf_components.cgf_client_module.HullAimingController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.HullAimingController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HullAimingController.deactivate (Runtime class dictionary)
- cgf_components.cgf_client_module.HullAimingController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HullAimingController.destroy (Runtime class dictionary)
- cgf_components.cgf_client_module.HullAimingController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HullAimingController.onSiegeStateChanged (Runtime class dictionary)
- cgf_components.cgf_client_module.HullAimingController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HullAimingController.setData (Runtime class dictionary)
- cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem.onRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem._clientColorSettingsChanged (Runtime class dictionary)
- cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ChangeModelOnColorBlindComponentSystem.onAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.ChangeModelOnDeathComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.TriggerVisualScriptComponentsSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.TriggerVisualScriptComponentsSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.TriggerVisualScriptComponentsSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.CombatMarker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.LobbyFlashMarkerVisibility - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.WeatherZoneUINotification - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.PersonalMissionsSelectionComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onPrefabLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.OnPlayerInZoneSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onVehicleLeaveWorld (Runtime class dictionary)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__removeActivePrefab (Runtime class dictionary)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.OnPlayerInZoneSystem.onRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onExitReaction (Runtime class dictionary)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.OnPlayerInZoneSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.OnPlayerInZoneSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onEnterReaction (Runtime class dictionary)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onAvatarVehicleChanged (Runtime class dictionary)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onAvatarReady (Runtime class dictionary)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.OnPlayerInZoneSystem.onAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.OnPlayerInZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.OnPlayerInZoneSystem._OnPlayerInZoneSystem__updatePlayerPrefab (Runtime class dictionary)
- cgf_components.cgf_client_module.ArmorInspectorComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.LobbyModule - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem.handleVisibilityRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem._LobbyMarkersVisibilitySystem__activateMarkerFromNonHeroTank (Runtime class dictionary)
- cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem.handleVisibilityAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem._LobbyMarkersVisibilitySystem__activateMarkerFromHeroTank (Runtime class dictionary)
- cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.LobbyMarkersVisibilitySystem._LobbyMarkersVisibilitySystem__onHeroTankAction (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverSoundComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.CommonTankAppearanceUpdateSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.CommonTankAppearanceUpdateSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CommonTankAppearanceUpdateSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverGroupSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.HoverGroupSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HoverGroupSystem.onHoverRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverGroupSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HoverGroupSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverGroupSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HoverGroupSystem.onHoverSoundRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverGroupSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HoverGroupSystem.onHoverAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverGroupSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HoverGroupSystem.onHoverSoundAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.CrashedTracksController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrashedTracksController.activate (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__setCrashedTrack (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrashedTracksController.receiveShotImpulse (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrashedTracksController.getTrackStates (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__reset (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__loadModel (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrashedTracksController.hasDebris (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrashedTracksController.addCrashedTrack (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrashedTracksController.setVehicle (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__setupTrackAssembler (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrashedTracksController.delCrashedTrack (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__hasCrashedTracks (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrashedTracksController.isRightTrackBroken (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrashedTracksController.deactivate (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__resetBrokenTracks (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrashedTracksController.isLeftTrackBroken (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrashedTracksController.getPairsCnt (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__getEmptyTrackStates (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__onModelLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrashedTracksController.destroy (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrashedTracksController.setVisible (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__setupTracksHiding (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__applyVisibilityMask (Runtime class dictionary)
- cgf_components.cgf_client_module.CrashedTracksController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrashedTracksController._CrashedTracksController__isBrokenButDebris (Runtime class dictionary)
- cgf_components.cgf_client_module.PetPrefabSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.PetPrefabSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.PetPrefabSystem._createPet (Runtime class dictionary)
- cgf_components.cgf_client_module.PetPrefabSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.PetPrefabSystem._setRTPC (Runtime class dictionary)
- cgf_components.cgf_client_module.PetPrefabSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.PetPrefabSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.PetPrefabSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.PetPrefabSystem.updateActivePet (Runtime class dictionary)
- cgf_components.cgf_client_module.PetPrefabSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.PetPrefabSystem._removePet (Runtime class dictionary)
- cgf_components.cgf_client_module.PetPrefabSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.PetPrefabSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.PetPrefabSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.PetPrefabSystem._onPrefabLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.PetPrefabSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.PetPrefabSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.cgf_client_module.PetPrefabSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.PetPrefabSystem._PetPrefabSystem__onServerSettingsChanged (Runtime class dictionary)
- cgf_components.cgf_client_module.PetPrefabSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.PetPrefabSystem.onUpdatePetPlace (Runtime class dictionary)
- cgf_components.cgf_client_module.PostBattleSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.PostBattleSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.PostBattleSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.PostBattleSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.PostBattleSystem.onAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.PostBattleSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.PostBattleSystem.applyArenaImage (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.CustomEffectManager - **DECLARES_PROPERTY** -> cgf_components.cgf_client_module.CustomEffectManager.variables (Runtime property descriptor)
- cgf_components.cgf_client_module.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CustomEffectManager.enable (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CustomEffectManager._CustomEffectManager__getScrollParams (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CustomEffectManager.enableSelectors (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CustomEffectManager.setWheelsData (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CustomEffectManager.setVehicle (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CustomEffectManager.disableSelectors (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CustomEffectManager.update (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CustomEffectManager.deactivate (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CustomEffectManager.getParameter (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CustomEffectManager.onGearUp (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CustomEffectManager.scheduleResetForEffect (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CustomEffectManager._CustomEffectManager__createChassisCenterNodes (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CustomEffectManager._CustomEffectManager__correctWaterNodes (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CustomEffectManager.remapNode (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CustomEffectManager.destroy (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CustomEffectManager.activate (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CustomEffectManager.disableDefaultSelectors (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarOperationsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.HangarOperationsComponent - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarOperationsComponent.getOperationObject (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.MapZoneSystem.commonUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.MapZoneSystem.periodUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__unsubscribeVehicleChanges (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__unsubscribeTrigger (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onVehicleLeaveWorld (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onExitRandomEventZone (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onExitZone (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onEnterZone (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onExitZoneHint (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onEnterRandomEventZone (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__subscribeVehicleChanges (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.MapZoneSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onEnterWeatherZone (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.MapZoneSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onEnterZoneHint (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onVehicleChanged (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__subscribeTrigger (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onAvatarReady (Runtime class dictionary)
- cgf_components.cgf_client_module.MapZoneSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.MapZoneSystem._MapZoneSystem__onExitWeatherZone (Runtime class dictionary)
- cgf_components.cgf_client_module.PowerModeActiveProgressLayers - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.PostBattleModule - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.CrashedTracksSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.CrashedTracksSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrashedTracksSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.StatisticDisplayComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- cgf_components.cgf_client_module.HangarCameraModule - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.ClientKillCamModule - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.SiegeEffectsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.SiegeEffectsController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.SiegeEffectsController._SiegeEffectsController__shake (Runtime class dictionary)
- cgf_components.cgf_client_module.SiegeEffectsController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.SiegeEffectsController.destroy (Runtime class dictionary)
- cgf_components.cgf_client_module.SiegeEffectsController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.SiegeEffectsController.onSiegeStateChanged (Runtime class dictionary)
- cgf_components.cgf_client_module.SiegeEffectsController - **DECLARES_METHOD** -> cgf_components.cgf_client_module.SiegeEffectsController.tick (Runtime class dictionary)
- cgf_components.cgf_client_module.OpenBrowserOnClickComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.OpenBrowserOnClickComponent - **DECLARES_METHOD** -> cgf_components.cgf_client_module.OpenBrowserOnClickComponent.doAction (Runtime class dictionary)
- cgf_components.cgf_client_module.OpenBrowserOnClickComponent - **DECLARES_METHOD** -> cgf_components.cgf_client_module.OpenBrowserOnClickComponent._OpenBrowserOnClickComponent__openBrowser (Runtime class dictionary)
- cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem._CommonTankAppearanceActivateSystem__deactivateAppearance (Runtime class dictionary)
- cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem._CommonTankAppearanceActivateSystem__destroyAppearance (Runtime class dictionary)
- cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CommonTankAppearanceActivateSystem._CommonTankAppearanceActivateSystem__activateAppearance (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleShadowManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.VehicleShadowManager - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleShadowManager.changeCameraMode (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleShadowManager - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleShadowManager.activate (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleShadowManager - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleShadowManager.updatePlayerTarget (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleShadowManager - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleShadowManager.deactivate (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleShadowManager - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleShadowManager.changePlayerTarget (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleShadowManager - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleShadowManager.registerCompoundModel (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleShadowManager - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleShadowManager.reattachCompoundModel (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleShadowManager - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleShadowManager.unregisterCompoundModel (Runtime class dictionary)
- cgf_components.cgf_client_module.KillCamVisualEffectComponentSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.KillCamVisualEffectComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.KillCamVisualEffectComponentSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.KillCamVisualEffectComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.KillCamVisualEffectComponentSystem._KillCamVisualEffectComponentSystem__triggerReaction (Runtime class dictionary)
- cgf_components.cgf_client_module.ClientUiModule - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.ColorComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__alignCenters (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__waitAABBLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__onCameraSwitched (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__projectViewportToWorld (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__getHangarVehicleCenter (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__handleResize (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem.tick (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem.alignCamera (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleToCameraAlignmentSystem.getTargetPosition (Runtime class dictionary)
- cgf_components.cgf_client_module.ArenaCameraSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.ArenaCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ArenaCameraSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.ArenaCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ArenaCameraSystem.onCameraRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.ArenaCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ArenaCameraSystem.getCameraTransform (Runtime class dictionary)
- cgf_components.cgf_client_module.ArenaCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ArenaCameraSystem.onCameraAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.RechargeableNitroRTPCComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.DestructibleEntityStatesSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.DestructibleEntityStatesSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.DestructibleEntityStatesSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.ZoneMarker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.ZoneMarker - **DECLARES_PROPERTY** -> cgf_components.cgf_client_module.ZoneMarker.markerProgress (Runtime property descriptor)
- cgf_components.cgf_client_module.ZoneMarker - **DECLARES_PROPERTY** -> cgf_components.cgf_client_module.ZoneMarker.duration (Runtime property descriptor)
- cgf_components.cgf_client_module.ZoneMarker - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ZoneMarker.isActive (Runtime class dictionary)
- cgf_components.cgf_client_module.AcceleratorStatusTrackerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.SerialNumberComponentSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.SerialNumberComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.SerialNumberComponentSystem._SerialNumberComponentSystem__getSerialNumberValue (Runtime class dictionary)
- cgf_components.cgf_client_module.SerialNumberComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.SerialNumberComponentSystem._SerialNumberComponentSystem__onLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.SerialNumberComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.SerialNumberComponentSystem._SerialNumberComponentSystem__getVehicle (Runtime class dictionary)
- cgf_components.cgf_client_module.SerialNumberComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.SerialNumberComponentSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.SerialNumberComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem.commonUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem._AcceleratorStatusTrackerComponentSystem__update (Runtime class dictionary)
- cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem.onRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem.onProcess (Runtime class dictionary)
- cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem.onAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AcceleratorStatusTrackerComponentSystem.periodUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.CompoundAppearanceDirtUpdateSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.CompoundAppearanceDirtUpdateSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CompoundAppearanceDirtUpdateSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem._setNitroEffect (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem._onNitroDeactivated (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem._onNitroActivated (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem._changeAppliedNitroCount (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleNitroExhaustEffectComponentSystem._isVehicleValid (Runtime class dictionary)
- cgf_components.cgf_client_module.HullAimingSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.HullAimingSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HullAimingSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.HullAimingSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HullAimingSystem._HullAimingSystem__deactivateAiming (Runtime class dictionary)
- cgf_components.cgf_client_module.TrackedStatisticComponentSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.TrackedStatisticComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__onVehicleStatisticsUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.TrackedStatisticComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__inBattleUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.TrackedStatisticComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.TrackedStatisticComponentSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.TrackedStatisticComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.TrackedStatisticComponentSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.TrackedStatisticComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.TrackedStatisticComponentSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.cgf_client_module.TrackedStatisticComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__onDossierResync (Runtime class dictionary)
- cgf_components.cgf_client_module.TrackedStatisticComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.TrackedStatisticComponentSystem.updateCounterValue (Runtime class dictionary)
- cgf_components.cgf_client_module.TrackedStatisticComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__onAvatarReady (Runtime class dictionary)
- cgf_components.cgf_client_module.TrackedStatisticComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__hangarUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem._shouldBeActive (Runtime class dictionary)
- cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem._activate (Runtime class dictionary)
- cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem._onActivated (Runtime class dictionary)
- cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem._deactivate (Runtime class dictionary)
- cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherSystem._updateHierarchy (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleToCameraAlignmentModule - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.ClientAbilitiesModule - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.ShotsReceiver - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- cgf_components.cgf_client_module.ShotsReceiver - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ShotsReceiver.receiveShot (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.HoverSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HoverSystem._HoverSystem__getGameObjectUnderCursor (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HoverSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HoverSystem.onIsHoveredRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HoverSystem.tick (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HoverSystem.onIsHoveredAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HoverSystem.onIsSelectableRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.NozzleControllerComponentSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.NozzleControllerComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.NozzleControllerComponentSystem.onAddedNozzle (Runtime class dictionary)
- cgf_components.cgf_client_module.NozzleControllerComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.NozzleControllerComponentSystem.onRemovedSync (Runtime class dictionary)
- cgf_components.cgf_client_module.NozzleControllerComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.NozzleControllerComponentSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.NozzleControllerComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.NozzleControllerComponentSystem.onAddedSync (Runtime class dictionary)
- cgf_components.cgf_client_module.NozzleControllerComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.NozzleControllerComponentSystem.onRemovedNozzle (Runtime class dictionary)
- cgf_components.cgf_client_module.TargetDesignatorSoundSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.TargetDesignatorSoundSystem - **INHERITS** -> gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher (Runtime class __bases__)
- cgf_components.cgf_client_module.TargetDesignatorSoundSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__play3DSound (Runtime class dictionary)
- cgf_components.cgf_client_module.TargetDesignatorSoundSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onStaticMarkerAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.TargetDesignatorSoundSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onVehiclePassengerUpdating (Runtime class dictionary)
- cgf_components.cgf_client_module.TargetDesignatorSoundSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__isEnemyVehicle (Runtime class dictionary)
- cgf_components.cgf_client_module.TargetDesignatorSoundSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.TargetDesignatorSoundSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.TargetDesignatorSoundSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__setGlobalState (Runtime class dictionary)
- cgf_components.cgf_client_module.TargetDesignatorSoundSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.TargetDesignatorSoundSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.cgf_client_module.TargetDesignatorSoundSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onSpottingIndicatorAction (Runtime class dictionary)
- cgf_components.cgf_client_module.TargetDesignatorSoundSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__playGlobalSound (Runtime class dictionary)
- cgf_components.cgf_client_module.TargetDesignatorSoundSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onVehicleFeedbackReceived (Runtime class dictionary)
- cgf_components.cgf_client_module.TargetDesignatorSoundSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onVehiclePassengerUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.CrestMovingEffectsComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- cgf_components.cgf_client_module.CrestMovingEffectsComponent - **INHERITS** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- cgf_components.cgf_client_module.CrestMovingEffectsComponent - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- cgf_components.cgf_client_module.CrestMovingEffectsComponent - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrestMovingEffectsComponent.onMechanicComponentReleasing (Runtime class dictionary)
- cgf_components.cgf_client_module.CrestMovingEffectsComponent - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrestMovingEffectsComponent.onStateTransition (Runtime class dictionary)
- cgf_components.cgf_client_module.CrestMovingEffectsComponent - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CrestMovingEffectsComponent.onMechanicComponentCatching (Runtime class dictionary)
- cgf_components.cgf_client_module.ClickVSEComponentsSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.ClickVSEComponentsSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ClickVSEComponentsSystem.handleComponentAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.ClickVSEComponentsSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ClickVSEComponentsSystem.handleComponentRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.ClickVSEComponentsSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ClickVSEComponentsSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.SequenceNetworkSyncSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.SequenceNetworkSyncSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.SequenceNetworkSyncSystem._SequenceNetworkSyncSystem__updateTime (Runtime class dictionary)
- cgf_components.cgf_client_module.SequenceNetworkSyncSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.SequenceNetworkSyncSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.SequenceNetworkSyncSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.SequenceNetworkSyncSystem._SequenceNetworkSyncSystem__syncSequence (Runtime class dictionary)
- cgf_components.cgf_client_module.SequenceNetworkSyncSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.SequenceNetworkSyncSystem._SequenceNetworkSyncSystem__trySyncTransition (Runtime class dictionary)
- cgf_components.cgf_client_module.SequenceNetworkSyncSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.SequenceNetworkSyncSystem._SequenceNetworkSyncSystem__syncLayer (Runtime class dictionary)
- cgf_components.cgf_client_module.SequenceNetworkSyncSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.SequenceNetworkSyncSystem._SequenceNetworkSyncSystem__trySyncActiveLayerIdx (Runtime class dictionary)
- cgf_components.cgf_client_module.GunAuditionsSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.GunAuditionsSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.GunAuditionsSystem.onGunAuditionAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.GunAuditionsSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.GunAuditionsSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.ClientWorld - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- cgf_components.cgf_client_module.ClientWorld - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ClientWorld._member_type_ (Runtime class dictionary)
- cgf_components.cgf_client_module.ColorSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.ColorSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ColorSystem.handleColorComponentAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.ColorSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ColorSystem.processingHandler (Runtime class dictionary)
- cgf_components.cgf_client_module.ColorSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ColorSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverGroupTrackerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.HoverGroupTrackerComponent - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HoverGroupTrackerComponent.removeHoveredGO (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverGroupTrackerComponent - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HoverGroupTrackerComponent.addHoveredGO (Runtime class dictionary)
- cgf_components.cgf_client_module.ShotColorTransmissionComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.VehicleHealthObserverSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.VehicleHealthObserverSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleHealthObserverSystem._VehicleHealthObserverSystem__determineState (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleHealthObserverSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleHealthObserverSystem._VehicleHealthObserverSystem__onHealthChanged (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleHealthObserverSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleHealthObserverSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.IsHighlighted - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.PowerModeRTPCComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.NozzleActivationSyncComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.DeathComponentSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.DeathComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.DeathComponentSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.CustomEffectManagerSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.CustomEffectManagerSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.CustomEffectManagerSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.Highlighter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.Highlighter - **DECLARES_PROPERTY** -> cgf_components.cgf_client_module.Highlighter.status (Runtime property descriptor)
- cgf_components.cgf_client_module.Highlighter - **DECLARES_METHOD** -> cgf_components.cgf_client_module.Highlighter.activate (Runtime class dictionary)
- cgf_components.cgf_client_module.Highlighter - **DECLARES_METHOD** -> cgf_components.cgf_client_module.Highlighter.suspendHighlight (Runtime class dictionary)
- cgf_components.cgf_client_module.Highlighter - **DECLARES_METHOD** -> cgf_components.cgf_client_module.Highlighter.highlight (Runtime class dictionary)
- cgf_components.cgf_client_module.Highlighter - **DECLARES_METHOD** -> cgf_components.cgf_client_module.Highlighter._Highlighter__doHighlightOperation (Runtime class dictionary)
- cgf_components.cgf_client_module.Highlighter - **DECLARES_METHOD** -> cgf_components.cgf_client_module.Highlighter._Highlighter__updateHighlightComponent (Runtime class dictionary)
- cgf_components.cgf_client_module.Highlighter - **DECLARES_PROPERTY** -> cgf_components.cgf_client_module.Highlighter.isOn (Runtime property descriptor)
- cgf_components.cgf_client_module.Highlighter - **DECLARES_METHOD** -> cgf_components.cgf_client_module.Highlighter.setVehicle (Runtime class dictionary)
- cgf_components.cgf_client_module.Highlighter - **DECLARES_PROPERTY** -> cgf_components.cgf_client_module.Highlighter.isSimpleEdge (Runtime property descriptor)
- cgf_components.cgf_client_module.Highlighter - **DECLARES_METHOD** -> cgf_components.cgf_client_module.Highlighter.removeHighlight (Runtime class dictionary)
- cgf_components.cgf_client_module.Highlighter - **DECLARES_METHOD** -> cgf_components.cgf_client_module.Highlighter.deactivate (Runtime class dictionary)
- cgf_components.cgf_client_module.Highlighter - **DECLARES_METHOD** -> cgf_components.cgf_client_module.Highlighter.resumeHighlight (Runtime class dictionary)
- cgf_components.cgf_client_module.Highlighter - **DECLARES_PROPERTY** -> cgf_components.cgf_client_module.Highlighter.isDisabled (Runtime property descriptor)
- cgf_components.cgf_client_module.Highlighter - **DECLARES_METHOD** -> cgf_components.cgf_client_module.Highlighter._Highlighter__getVehicle (Runtime class dictionary)
- cgf_components.cgf_client_module.Highlighter - **DECLARES_METHOD** -> cgf_components.cgf_client_module.Highlighter.destroy (Runtime class dictionary)
- cgf_components.cgf_client_module.Highlighter - **DECLARES_METHOD** -> cgf_components.cgf_client_module.Highlighter.setVehicleOwnership (Runtime class dictionary)
- cgf_components.cgf_client_module.Highlighter - **DECLARES_METHOD** -> cgf_components.cgf_client_module.Highlighter._Highlighter__removeHighlightComponent (Runtime class dictionary)
- cgf_components.cgf_client_module.SoundOnDeathComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.LobbyMarkersSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.LobbyMarkersSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.LobbyMarkersSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.LobbyMarkersSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.LobbyMarkersSystem._LobbyMarkersSystem__getMarkerView (Runtime class dictionary)
- cgf_components.cgf_client_module.LobbyMarkersSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.LobbyMarkersSystem.handleMarkerAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.LobbyMarkersSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.LobbyMarkersSystem._LobbyMarkersSystem__getRootEntity (Runtime class dictionary)
- cgf_components.cgf_client_module.LobbyMarkersSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.LobbyMarkersSystem.handleMarkerRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.StateMachineNetworkSyncSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.StateMachineNetworkSyncSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.StateMachineNetworkSyncSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.EffectOnShotComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.PetModule - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module - **IMPORTS** -> Vehicular (Runtime module namespace reference)
- cgf_components.cgf_client_module.ChangeModelOnColorBlindComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.HighlightSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.HighlightSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HighlightSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.HighlightSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HighlightSystem._HighlightSystem__edgeDetectDynamicModel (Runtime class dictionary)
- cgf_components.cgf_client_module.HighlightSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HighlightSystem.onHighlightComponentRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.HighlightSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HighlightSystem.onDynamicModelHighlightRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.HighlightSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HighlightSystem.onHoverRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.HighlightSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HighlightSystem._HighlightSystem__enableGroupDraw (Runtime class dictionary)
- cgf_components.cgf_client_module.HighlightSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HighlightSystem.onDynamicModelHighlightAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.HighlightSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HighlightSystem.onHoverAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.ShotReceiverSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.ShotReceiverSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ShotReceiverSystem._ShotReceiverSystem__onShot (Runtime class dictionary)
- cgf_components.cgf_client_module.ShotReceiverSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ShotReceiverSystem._ShotReceiverSystem__processExplosion (Runtime class dictionary)
- cgf_components.cgf_client_module.ShotReceiverSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ShotReceiverSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.ShotReceiverSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ShotReceiverSystem._ShotReceiverSystem__processSound (Runtime class dictionary)
- cgf_components.cgf_client_module.ShotReceiverSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.ShotReceiverSystem._ShotReceiverSystem__processEffect (Runtime class dictionary)
- cgf_components.cgf_client_module.RTPCComponentSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.RTPCComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.RTPCComponentSystem.getVehicleComponentForRTPC (Runtime class dictionary)
- cgf_components.cgf_client_module.RTPCComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.RTPCComponentSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.cgf_client_module.RTPCComponentSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.RTPCComponentSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.LobbyFlashMarker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.EffectOnDeathComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.HangarCameraSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem.setMinDist (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem.activateCamera (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem.cameraExists (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem.moveCamera (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem.tick (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem.switchToTank (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)
- cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherComponent - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherComponent.clear (Runtime class dictionary)
- cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherComponent - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherComponent.subscribe (Runtime class dictionary)
- cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherComponent - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AvatarAttachedVehicleWatcherComponent.destroy (Runtime class dictionary)
- cgf_components.cgf_client_module.HighlighterSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.HighlighterSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HighlighterSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.HoverableComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.RocketAccelerationStateListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.VehicleStickersSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.VehicleStickersSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleStickersSystem.getReceiverId (Runtime class dictionary)
- cgf_components.cgf_client_module.VehicleStickersSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.VehicleStickersSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.AttackArtilleryFortColorSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.AttackArtilleryFortColorSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AttackArtilleryFortColorSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.cgf_client_module.AttackArtilleryFortColorSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AttackArtilleryFortColorSystem.colorSettingsChanged (Runtime class dictionary)
- cgf_components.cgf_client_module.AttackArtilleryFortColorSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AttackArtilleryFortColorSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.AttackArtilleryFortColorSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AttackArtilleryFortColorSystem.handleColorComponentAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.AttackArtilleryFortColorSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AttackArtilleryFortColorSystem.changeColor (Runtime class dictionary)
- cgf_components.cgf_client_module.AttackArtilleryFortColorSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AttackArtilleryFortColorSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.cgf_client_module.GFMarkersCreatorSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.GFMarkersCreatorSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.GFMarkersCreatorSystem.onMarkerRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.GFMarkersCreatorSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.GFMarkersCreatorSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.GFMarkersCreatorSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.GFMarkersCreatorSystem.onMarkerAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarOperationsSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.HangarOperationsSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarOperationsSystem.onHangarOperationAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarOperationsSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarOperationsSystem.onVehicleClickAction (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarOperationsSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarOperationsSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarOperationsSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarOperationsSystem.getVehicleForOperation (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarOperationsSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarOperationsSystem.onSelectionAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarOperationsSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarOperationsSystem.onHangarOperationRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarOperationsSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarOperationsSystem.setVehicleGOForOperation (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarOperationsSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarOperationsSystem.tick (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarOperationsSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarOperationsSystem.onSelectionRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarOperationsSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarOperationsSystem.setStagesForOperation (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarOperationsSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarOperationsSystem.addTimer (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarOperationsSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarOperationsSystem.getStagesForOperation (Runtime class dictionary)
- cgf_components.cgf_client_module.RocketAccelerationSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.RocketAccelerationSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.RocketAccelerationSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.PowerModeMechanicSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.PowerModeMechanicSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.PowerModeMechanicSystem.commonUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.PowerModeMechanicSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.PowerModeMechanicSystem.periodUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.PowerModeMechanicSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.PowerModeMechanicSystem._PowerModeMechanicSystem__getPowerModeActiveProgress (Runtime class dictionary)
- cgf_components.cgf_client_module.PowerModeMechanicSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.PowerModeMechanicSystem._PowerModeMechanicSystem__requestActiveProgressLayer (Runtime class dictionary)
- cgf_components.cgf_client_module.PowerModeMechanicSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.PowerModeMechanicSystem._PowerModeMechanicSystem__setEnginePowerMode (Runtime class dictionary)
- cgf_components.cgf_client_module.NozzleController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.AuditionsSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.AuditionsSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AuditionsSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarAppearanceSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.HangarAppearanceSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarAppearanceSystem._HangarAppearanceSystem__activateAppearance (Runtime class dictionary)
- cgf_components.cgf_client_module.HangarAppearanceSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.HangarAppearanceSystem.update (Runtime class dictionary)
- cgf_components.cgf_client_module.SoundOnShotComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.AccuracyStacksMechanicSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.AccuracyStacksMechanicSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AccuracyStacksMechanicSystem.commonUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.AccuracyStacksMechanicSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AccuracyStacksMechanicSystem.onAccuracyStacksRTPCRemoved (Runtime class dictionary)
- cgf_components.cgf_client_module.AccuracyStacksMechanicSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AccuracyStacksMechanicSystem.periodUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.AccuracyStacksMechanicSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AccuracyStacksMechanicSystem.onAccuracyStacksRTPCProcess (Runtime class dictionary)
- cgf_components.cgf_client_module.AccuracyStacksMechanicSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AccuracyStacksMechanicSystem.onAccuracyStacksRTPCAdded (Runtime class dictionary)
- cgf_components.cgf_client_module.AccuracyStacksMechanicSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AccuracyStacksMechanicSystem._AccuracyStacksMechanicSystem__getAccuracyStacksProgress (Runtime class dictionary)
- cgf_components.cgf_client_module.AccuracyStacksMechanicSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.AccuracyStacksMechanicSystem._AccuracyStacksMechanicSystem__setAccuracyStacksRTPC (Runtime class dictionary)
- cgf_components.cgf_client_module.RocketAccelerationTerrainEffect - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.SerialNumberSwitcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.SerialNumberSwitcher - **DECLARES_METHOD** -> cgf_components.cgf_client_module.SerialNumberSwitcher.getPrefabPath (Runtime class dictionary)
- cgf_components.cgf_client_module.ClientArmorInspectorModule - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.SelectionComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.cgf_client_module.DetachedTurretSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.cgf_client_module.DetachedTurretSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.DetachedTurretSystem.commonUpdate (Runtime class dictionary)
- cgf_components.cgf_client_module.DetachedTurretSystem - **DECLARES_METHOD** -> cgf_components.cgf_client_module.DetachedTurretSystem.periodUpdate (Runtime class dictionary)