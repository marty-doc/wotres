# Vehicle

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/Vehicle
- **Objects:** 350
- **Updated:** 2026-12-02 10:57:08

## Objects

### Vehicle

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/Vehicle.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 99, 
  "attribute_names": [
    "ASPECT", 
    "ATTACK_REASON", 
    "ATTACK_REASON_INDICES", 
    "AreaDestructibles", 
    "ArenaCameraSystem", 
    "ArmorHitPlacement", 
    "BWEntitiyComponentTracker", 
    "BattleAbilitiesComponent", 
    "BattleReplay", 
    "BigWorld", 
    "CGF", 
    "DEFAULT_GUN_BURST", 
    "DEFAULT_TRACK_HIT_VECTOR", 
    "DamageFromShotDecoder", 
    "DamageZoneType", 
    "DebuffInfo", 
    "DestructiblesCache", 
    "EFFECT_MATERIALS", 
    "EFFECT_MATERIAL_INDEXES_BY_NAMES", 
    "GAME", 
    "GunInfoAssembler", 
    "HIGH_ENERGY_COLLISION_D", 
    "IAppearanceCache", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "ISettingsCore", 
    "ISpecialSoundCtrl", 
    "InstantStatuses", 
    "LOW_ENERGY_COLLISION_D", 
    "List", 
    "Math", 
    "ReprInjector", 
    "SPT_MATKIND", 
    "SegmentCollisionResultExt", 
    "ShakeReason", 
    "ShotDamageComponent", 
    "SoftException", 
    "SoundStartParam", 
    "Statuses", 
    "StubCollisionComponent", 
    "StunInfo", 
    "TRIGGER_TYPE", 
    "TankPartIndexes", 
    "TankPartNames", 
    "TankSoundObjectsIndexes", 
    "TransformComponent", 
    "TriggersManager", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_HIT_EFFECT", 
    "VEHICLE_SIEGE_STATE", 
    "VEHICLE_VIEW_STATE", 
    "Vehicle", 
    "VehicleAppearanceCacheInfo", 
    "VehicleMechanicKeys", 
    "VehiclePickupComponent", 
    "WoT", 
    "_FET", 
    "_Vector4Provider", 
    "_VehicleSpeedProvider", 
    "_g_respawnQueue", 
    "_logVehicle", 
    "_logger", 
    "_stripVehCompDescrIfRoaming", 
    "absolute_import", 
    "avatar_getter", 
    "calcSurfaceMaterialNearPoint", 
    "constants", 
    "createVehicleEvents", 
    "createWheelFilters", 
    "decodeGunAngles", 
    "dependency", 
    "division", 
    "functools", 
    "g_playerEvents", 
    "game_events", 
    "getMatinfo", 
    "getSoundNotifications", 
    "getVehicleDescrMechanicParams", 
    "getVehicleMechanicComponent", 
    "invokeInstantStatusForVehicle", 
    "logging", 
    "math", 
    "namedtuple", 
    "nextTick", 
    "physics_shared", 
    "random", 
    "resolveShotPrefabEffect", 
    "typing", 
    "var_storage", 
    "vehicle_composition", 
    "vehicle_getter", 
    "vehicles", 
    "weakref"
  ]
}

**Additional Topics:** Vehicles

### Vehicle.ASPECT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### Vehicle.ArenaCameraSystem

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

**Additional Topics:** Battle Logic, Camera and View, Platform and System Integration, Vehicles

### Vehicle.ArenaCameraSystem.getCameraTransform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.ArenaCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Platform and System Integration, Vehicles

### Vehicle.ArenaCameraSystem.onCameraAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraComponent, transformComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.ArenaCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Platform and System Integration, Vehicles

### Vehicle.ArenaCameraSystem.onCameraRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.ArenaCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Platform and System Integration, Vehicles

### Vehicle.ArenaCameraSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.ArenaCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Platform and System Integration, Vehicles

### Vehicle.ArmorHitPlacement

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  WHEEL

  REGULAR

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "REGULAR", 
    "WHEEL", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Armor and Protection, Vehicles

### Vehicle.ArmorHitPlacement.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

(self: handle) -> str

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.ArmorHitPlacement"
}

**Additional Topics:** Armor and Protection, Vehicles

### Vehicle.BWEntitiyComponentTracker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### Vehicle.BWEntitiyComponentTracker.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.BWEntitiyComponentTracker"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### Vehicle.BWEntitiyComponentTracker.onDynamicComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.BWEntitiyComponentTracker"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### Vehicle.BattleAbilitiesComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_getEquipmentComp", 
    "_removeHealOverTime", 
    "_removeHealing", 
    "_removeInspire", 
    "refreshBuffEffects", 
    "set_debuff", 
    "set_healOverTime", 
    "set_healing", 
    "set_healingEffect", 
    "set_inspired", 
    "set_inspiringEffect"
  ], 
  "bases": [
    "vehicle_systems.entity_components.VehicleComponent"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### Vehicle.BattleAbilitiesComponent._getEquipmentComp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.BattleAbilitiesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### Vehicle.BattleAbilitiesComponent._removeHealOverTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.BattleAbilitiesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### Vehicle.BattleAbilitiesComponent._removeHealing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.BattleAbilitiesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### Vehicle.BattleAbilitiesComponent._removeInspire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.BattleAbilitiesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### Vehicle.BattleAbilitiesComponent.set_debuff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.BattleAbilitiesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### Vehicle.BattleAbilitiesComponent.set_healOverTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.BattleAbilitiesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### Vehicle.BattleAbilitiesComponent.set_inspired

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.BattleAbilitiesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### Vehicle.BattleAbilitiesComponent.set_inspiringEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.BattleAbilitiesComponent"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### Vehicle.DamageFromShotDecoder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ShotPoint", 
    "_ENCODED_SEGMENT_BITS", 
    "_PRIMARY_COLLISION_INDEX", 
    "collideHitPoint", 
    "convertComponentIndex", 
    "convertDynCollisionToParentCtx", 
    "encodeHitPoint", 
    "getNetworkIDFromEncodedHitPoint", 
    "getPartIndexByNetworkID", 
    "getPartName", 
    "hasDamaged", 
    "parseDamageStickerHitPoint", 
    "parseHitPoint", 
    "parseHitPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Damage and Destruction, Vehicles

### Vehicle.DamageFromShotDecoder.ShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

ShotPoint(componentName, componentIdx, matrix, hitEffectCode, hitEffectGroup, isDynCollision, hitType, shellType, caliber, normal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.DamageFromShotDecoder"
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, Visual Effects, Entities and Components

### Vehicle.DamageFromShotDecoder.collideHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, compIdx, startPoint, endPoint, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Vehicles

### Vehicle.DamageFromShotDecoder.convertComponentIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (compIdx, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### Vehicle.DamageFromShotDecoder.convertDynCollisionToParentCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, collisionRes, compIdx, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Vehicles

### Vehicle.DamageFromShotDecoder.encodeHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Vehicles

### Vehicle.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Networking and Protocols, Vehicles

### Vehicle.DamageFromShotDecoder.getPartIndexByNetworkID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, spaceID, networkID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Networking and Protocols, Vehicles

### Vehicle.DamageFromShotDecoder.getPartName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (partIndex, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Vehicles

### Vehicle.DamageFromShotDecoder.hasDamaged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleHitEffectCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Vehicles

### Vehicle.DamageFromShotDecoder.parseDamageStickerHitPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### Vehicle.DamageFromShotDecoder.parseHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoint, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Vehicles

### Vehicle.DamageFromShotDecoder.parseHitPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoints, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Vehicles

### Vehicle.DamageZoneType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  FIRE_DAMAGE_ZONE

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "FIRE_DAMAGE_ZONE", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Damage and Destruction, Maps and Environment, Vehicles

### Vehicle.DamageZoneType.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

(self: handle) -> str

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.DamageZoneType"
}

**Additional Topics:** Damage and Destruction, Maps and Environment, Vehicles

### Vehicle.DebuffInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

DebuffInfo(duration, animated)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "animated", 
    "duration"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicles

### Vehicle.DebuffInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.DebuffInfo"
}

**Additional Topics:** Vehicles

### Vehicle.DebuffInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new DebuffInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.DebuffInfo"
}

**Additional Topics:** Vehicles

### Vehicle.DebuffInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new DebuffInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.DebuffInfo"
}

**Additional Topics:** Vehicles

### Vehicle.DebuffInfo.animated

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.DebuffInfo"
}

**Additional Topics:** Vehicles

### Vehicle.DebuffInfo.duration

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.DebuffInfo"
}

**Additional Topics:** Vehicles

### Vehicle.GAME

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

**Additional Topics:** Vehicles

### Vehicle.GunInfoAssembler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AccessReactions", 
    "VariableStorageAccess", 
    "_SLOTS", 
    "_isStorageRequired", 
    "assemble", 
    "checkSlotMarker", 
    "update"
  ], 
  "bases": [
    "vehicle_systems.components.vehicle_assembly_manager.Assembler"
  ]
}

**Additional Topics:** Vehicles

### Vehicle.GunInfoAssembler._isStorageRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.GunInfoAssembler"
}

**Additional Topics:** Vehicles

### Vehicle.GunInfoAssembler.assemble

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, slotMarker, queue, varStorageAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.GunInfoAssembler"
}

**Additional Topics:** Vehicles

### Vehicle.GunInfoAssembler.checkSlotMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.GunInfoAssembler"
}

**Additional Topics:** Battle Interface and HUD, Vehicles

### Vehicle.GunInfoAssembler.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (appearance, varName, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.GunInfoAssembler"
}

**Additional Topics:** Vehicles

### Vehicle.HIGH_ENERGY_COLLISION_D

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicles

### Vehicle.IAppearanceCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear", 
    "getAppearance", 
    "loadResources", 
    "removeAppearance", 
    "stopLoading", 
    "unloadResources"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Vehicles

### Vehicle.IAppearanceCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IAppearanceCache"
}

**Additional Topics:** Vehicle Customization, Vehicles

### Vehicle.IAppearanceCache.getAppearance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IAppearanceCache"
}

**Additional Topics:** Vehicle Customization, Vehicles

### Vehicle.IAppearanceCache.loadResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IAppearanceCache"
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, Vehicles

### Vehicle.IAppearanceCache.removeAppearance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IAppearanceCache"
}

**Additional Topics:** Vehicle Customization, Vehicles

### Vehicle.IAppearanceCache.stopLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IAppearanceCache"
}

**Additional Topics:** Vehicle Customization, Vehicles

### Vehicle.IAppearanceCache.unloadResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IAppearanceCache"
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, Vehicles

### Vehicle.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Vehicles

### Vehicle.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Vehicle.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Vehicles

### Vehicle.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Vehicles

### Vehicle.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Vehicle.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Vehicle.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Vehicle.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Vehicle.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Vehicle.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Vehicle.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Vehicle.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication, Vehicles

### Vehicle.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Controls and Input, Social Features and Communication, Vehicles

### Vehicle.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Security and Validation, Vehicles

### Vehicle.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Vehicle.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording, Vehicles

### Vehicle.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Vehicle.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Vehicles

### Vehicle.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Vehicles

### Vehicle.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Vehicle.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Vehicles

### Vehicle.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Vehicle.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Missions and Objectives, Vehicles

### Vehicle.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Vehicle.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Vehicles

### Vehicle.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Vehicle.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Vehicle.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Vehicle.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Vehicle.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Vehicle.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Vehicle.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Vehicle.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Vehicles

### Vehicle.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Vehicle.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Vehicles

### Vehicle.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Vehicles

### Vehicle.ISettingsCore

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

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### Vehicle.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### Vehicle.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### Vehicle.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### Vehicle.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### Vehicle.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### Vehicle.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### Vehicle.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### Vehicle.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### Vehicle.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### Vehicle.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### Vehicle.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### Vehicle.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### Vehicle.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### Vehicle.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### Vehicle.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### Vehicle.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### Vehicle.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### Vehicle.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Vehicles, XML and Game Configuration

### Vehicle.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### Vehicle.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### Vehicle.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### Vehicle.ISpecialSoundCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "arenaMusicSetup", 
    "checkTagForSpecialVoice", 
    "getVoiceoverByTankmanTagOrVehicle", 
    "getVoiceoverSpecialModesByTag", 
    "setPlayerVehicle", 
    "specialVoice"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Sound and Audio, Vehicles

### Vehicle.ISpecialSoundCtrl.arenaMusicSetup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Battle Logic, Vehicles

### Vehicle.ISpecialSoundCtrl.checkTagForSpecialVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Vehicles

### Vehicle.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Vehicles

### Vehicle.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Vehicles

### Vehicle.ISpecialSoundCtrl.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Vehicles

### Vehicle.ISpecialSoundCtrl.specialVoice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Vehicles

### Vehicle.LOW_ENERGY_COLLISION_D

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicles

### Vehicle.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** Vehicles

### Vehicle.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.List"
}

**Additional Topics:** Vehicles

### Vehicle.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### Vehicle.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.ReprInjector"
}

**Additional Topics:** Vehicles

### Vehicle.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.ReprInjector"
}

**Additional Topics:** Vehicles

### Vehicle.SPT_MATKIND

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LEAVES", 
    "SOLID"
  ], 
  "bases": []
}

**Additional Topics:** Vehicles

### Vehicle.SegmentCollisionResultExt

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SegmentCollisionResultExt(dist, hitAngleCos, matInfo, compName)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "compName", 
    "dist", 
    "hitAngleCos", 
    "matInfo"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Localization and Text, Vehicles

### Vehicle.SegmentCollisionResultExt._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.SegmentCollisionResultExt"
}

**Additional Topics:** Localization and Text, Vehicles

### Vehicle.SegmentCollisionResultExt._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SegmentCollisionResultExt object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.SegmentCollisionResultExt"
}

**Additional Topics:** Localization and Text, Vehicles

### Vehicle.SegmentCollisionResultExt._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SegmentCollisionResultExt object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.SegmentCollisionResultExt"
}

**Additional Topics:** Localization and Text, Vehicles

### Vehicle.SegmentCollisionResultExt.compName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.SegmentCollisionResultExt"
}

**Additional Topics:** Localization and Text, Vehicles

### Vehicle.SegmentCollisionResultExt.dist

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.SegmentCollisionResultExt"
}

**Additional Topics:** Localization and Text, Vehicles

### Vehicle.SegmentCollisionResultExt.hitAngleCos

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.SegmentCollisionResultExt"
}

**Additional Topics:** Localization and Text, Vehicles

### Vehicle.SegmentCollisionResultExt.matInfo

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.SegmentCollisionResultExt"
}

**Additional Topics:** Localization and Text, Vehicles

### Vehicle.ShakeReason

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

**Additional Topics:** Vehicles

### Vehicle.ShotDamageComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### Vehicle.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### Vehicle.SoundStartParam

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SoundStartParam(name, value)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Sound and Audio, Vehicles

### Vehicle.SoundStartParam._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.SoundStartParam"
}

**Additional Topics:** Sound and Audio, Vehicles

### Vehicle.SoundStartParam._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SoundStartParam object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.SoundStartParam"
}

**Additional Topics:** Sound and Audio, Vehicles

### Vehicle.SoundStartParam._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SoundStartParam object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.SoundStartParam"
}

**Additional Topics:** Sound and Audio, Vehicles

### Vehicle.SoundStartParam.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.SoundStartParam"
}

**Additional Topics:** Sound and Audio, Vehicles

### Vehicle.SoundStartParam.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.SoundStartParam"
}

**Additional Topics:** Sound and Audio, Vehicles

### Vehicle.StubCollisionComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_BBOX_DISTANCE", 
    "_BBOX_MAX", 
    "_BBOX_MIN", 
    "_NORMAL", 
    "_SIZE", 
    "collideAllWorld", 
    "collideLocal", 
    "collideLocalPoint", 
    "collideLocalRecursively", 
    "collideShape", 
    "collideWorld", 
    "collideWorldRecursively", 
    "getBoundingBox", 
    "getColliderID", 
    "getParentPartIndex", 
    "getPartGameObject", 
    "getPartName", 
    "getPartTransform", 
    "getPartTransformProvider", 
    "hasAttachment", 
    "maxStaticPartIndex", 
    "partIndices", 
    "setOnAttachmentsUpdated", 
    "spaceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### Vehicle.StubCollisionComponent.collideAllWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, start, end)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.StubCollisionComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### Vehicle.StubCollisionComponent.collideLocal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex, start, end)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.StubCollisionComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### Vehicle.StubCollisionComponent.collideLocalPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex, point, maxDistance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.StubCollisionComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### Vehicle.StubCollisionComponent.collideLocalRecursively

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex, start, end)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.StubCollisionComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### Vehicle.StubCollisionComponent.collideShape

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex, vertices, extent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.StubCollisionComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### Vehicle.StubCollisionComponent.collideWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex, start, end)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.StubCollisionComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### Vehicle.StubCollisionComponent.collideWorldRecursively

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex, start, end)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.StubCollisionComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### Vehicle.StubCollisionComponent.getBoundingBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.StubCollisionComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### Vehicle.StubCollisionComponent.getColliderID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.StubCollisionComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### Vehicle.StubCollisionComponent.getParentPartIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.StubCollisionComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### Vehicle.StubCollisionComponent.getPartGameObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.StubCollisionComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### Vehicle.StubCollisionComponent.getPartName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.StubCollisionComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### Vehicle.StubCollisionComponent.getPartTransform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.StubCollisionComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### Vehicle.StubCollisionComponent.getPartTransformProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.StubCollisionComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### Vehicle.StubCollisionComponent.hasAttachment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.StubCollisionComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### Vehicle.StubCollisionComponent.maxStaticPartIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.StubCollisionComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### Vehicle.StubCollisionComponent.partIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.StubCollisionComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### Vehicle.StubCollisionComponent.setOnAttachmentsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.StubCollisionComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### Vehicle.StubCollisionComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.StubCollisionComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### Vehicle.StunInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

StunInfo(startTime, endTime, duration, totalTime)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "duration", 
    "endTime", 
    "startTime", 
    "totalTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicles

### Vehicle.StunInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.StunInfo"
}

**Additional Topics:** Vehicles

### Vehicle.StunInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new StunInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.StunInfo"
}

**Additional Topics:** Vehicles

### Vehicle.StunInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new StunInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.StunInfo"
}

**Additional Topics:** Vehicles

### Vehicle.StunInfo.duration

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.StunInfo"
}

**Additional Topics:** Vehicles

### Vehicle.StunInfo.endTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.StunInfo"
}

**Additional Topics:** Vehicles

### Vehicle.StunInfo.startTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.StunInfo"
}

**Additional Topics:** Vehicles

### Vehicle.StunInfo.totalTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.StunInfo"
}

**Additional Topics:** Vehicles

### Vehicle.TRIGGER_TYPE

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

**Additional Topics:** Vehicles

### Vehicle.TankPartIndexes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### Vehicle.TankPartIndexes.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.TankPartIndexes"
}

**Additional Topics:** Vehicles

### Vehicle.TankSoundObjectsIndexes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CHASSIS", 
    "COUNT", 
    "ENGINE", 
    "GUN", 
    "HIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Sound and Audio

### Vehicle.VEHICLE_HIT_EFFECT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ARMOR_NOT_PIERCED", 
    "ARMOR_PIERCED", 
    "ARMOR_PIERCED_DEVICE_DAMAGED", 
    "ARMOR_PIERCED_NO_DAMAGE", 
    "CRITICAL_HIT", 
    "FINAL_RICOCHET", 
    "INTERMEDIATE_RICOCHET", 
    "INVALID", 
    "MAX_CODE", 
    "PIERCED_DAMAGED_HITS", 
    "PIERCED_HITS", 
    "RICOCHETS", 
    "_GROUP_MAPPING", 
    "getEffectGroup"
  ], 
  "bases": []
}

**Additional Topics:** Visual Effects, Vehicles

### Vehicle.VEHICLE_HIT_EFFECT.getEffectGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitEffect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.VEHICLE_HIT_EFFECT"
}

**Additional Topics:** Visual Effects, Vehicles

### Vehicle.VEHICLE_SIEGE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT_MODE", 
    "DISABLED", 
    "ENABLED", 
    "PERSISTENT", 
    "PILLBOX_ENABLED", 
    "SIEGE_MODE", 
    "SWITCHING", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "getMode", 
    "isEnabled", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Vehicles

### Vehicle.VEHICLE_SIEGE_STATE.getMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### Vehicle.VEHICLE_SIEGE_STATE.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Vehicles

### Vehicle.VEHICLE_SIEGE_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Vehicles

### Vehicle.VEHICLE_VIEW_STATE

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

**Additional Topics:** User Interface, Vehicles

### Vehicle.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 154, 
  "attribute_names": [
    "_Vehicle__appearanceCache", 
    "_Vehicle__checkDelayedRespawn", 
    "_Vehicle__getCollisionComponent", 
    "_Vehicle__getDynamicImpulse", 
    "_Vehicle__getImpulse", 
    "_Vehicle__initAdditionalFilters", 
    "_Vehicle__logVehicle", 
    "_Vehicle__onActivateAppearance", 
    "_Vehicle__onAppearanceReady", 
    "_Vehicle__onCreateAppearanceComponents", 
    "_Vehicle__onVehicleDeath", 
    "_Vehicle__onVehicleInfoAdded", 
    "_Vehicle__resetAppearance", 
    "_Vehicle__setDamageStickers", 
    "_Vehicle__settingsCore", 
    "_Vehicle__showDynamicCollisionEffect", 
    "_Vehicle__showStaticCollisionEffect", 
    "_Vehicle__specialSounds", 
    "_Vehicle__startWGPhysics", 
    "_Vehicle__stopExtras", 
    "_Vehicle__stopWGPhysics", 
    "_Vehicle__updateCachedStunInfo", 
    "_Vehicle__updateModifiers", 
    "_isDestructibleMayBeBroken", 
    "activeGunIndexes", 
    "addCameraCollider", 
    "addModel", 
    "battleModifiers", 
    "calcMaxComponentIdx", 
    "cameraTargetMatrix", 
    "changeVehicleExtrasSetting", 
    "collideSegmentExt", 
    "confirmTurretDetachment", 
    "deferredRespawnVehicle", 
    "delModel", 
    "drawEdge", 
    "dualGunIndex", 
    "events", 
    "getAimParams", 
    "getBounds", 
    "getDescr", 
    "getExtraHitPoint", 
    "getGunBurstParams", 
    "getMasterVehID", 
    "getMatinfo", 
    "getOptionalDevices", 
    "getServerGunAngles", 
    "getSiegeSwitchTimeLeft", 
    "getSpeed", 
    "getStunInfo", 
    "getVehicleMechanicComponent", 
    "getVseContextInstance", 
    "guiSessionProvider", 
    "hasMovingFlags", 
    "hasSpeedometer", 
    "isAlive", 
    "isEnteringWorld", 
    "isMainMultiGun", 
    "isOnFire", 
    "isPitchHullAimingAvailable", 
    "isPlayerTeam", 
    "isPostmortemViewPointDefined", 
    "isScout", 
    "isTrackWithinTrack", 
    "isTurretDetached", 
    "isTurretDetachmentConfirmationNeeded", 
    "isTurretMarkedForDetachment", 
    "isWheeledTech", 
    "label", 
    "lobbyContext", 
    "maxHealth", 
    "notifyInputKeysDown", 
    "onActiveDualGunChanged", 
    "onArenaDestroyed", 
    "onDebuffEffectApplied", 
    "onDestroy", 
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed", 
    "onEnterWorld", 
    "onExtraHitted", 
    "onHealthChanged", 
    "onLeaveWorld", 
    "onPushed", 
    "onSiegeStateUpdated", 
    "onStaticCollision", 
    "onVehiclePickup", 
    "quickShellChangerIsActive", 
    "refreshNationalVoice", 
    "reload", 
    "removeCameraCollider", 
    "removeEdge", 
    "resetProperties", 
    "respawnVehicle", 
    "set_burnoutLevel", 
    "set_crewCompactDescrs", 
    "set_customRoleSlotTypeId", 
    "set_damageStickers", 
    "set_disabledSwitches", 
    "set_dotEffect", 
    "set_engineMode", 
    "set_enhancements", 
    "set_gunAnglesPacked", 
    "set_health", 
    "set_isBlockingCapture", 
    "set_isCrewActive", 
    "set_isHidden", 
    "set_isSpeedCapturing", 
    "set_isStrafing", 
    "set_onRespawnReloadTimeFactor", 
    "set_perks", 
    "set_perksRibbonNotify", 
    "set_postmortemViewPointName", 
    "set_publicInfo", 
    "set_publicStateModifiers", 
    "set_quickShellChangerFactor", 
    "set_remoteCamera", 
    "set_setups", 
    "set_setupsIndexes", 
    "set_siegeState", 
    "set_steeringAngles", 
    "set_stunInfo", 
    "set_vehPostProgression", 
    "set_wheelsScroll", 
    "set_wheelsState", 
    "show", 
    "showAmmoBayEffect", 
    "showCollisionEffect", 
    "showDamageFromExplosion", 
    "showDamageFromShot", 
    "showRammingEffect", 
    "showShooting", 
    "showSplashHitEffect", 
    "showVehicleCollisionEffect", 
    "speedInfo", 
    "startGUIVisual", 
    "startVisual", 
    "stopGUIVisual", 
    "stopVisual", 
    "turnoffThrottle", 
    "twinGunIndexes", 
    "typeCompDescr", 
    "updateLaserSight", 
    "updateStunInfo", 
    "updateTimeBetweenShots", 
    "wheelsScrollFilters", 
    "wheelsScrollSmoothed", 
    "wheelsSteeringFilters", 
    "wheelsSteeringSmoothed"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "cgf_script.entity_dyn_components.BWEntitiyComponentTracker", 
    "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent"
  ]
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle._Vehicle__checkDelayedRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### Vehicle.Vehicle._Vehicle__getCollisionComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### Vehicle.Vehicle._Vehicle__getDynamicImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed, maxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle._Vehicle__getImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle._Vehicle__initAdditionalFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle._Vehicle__logVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, logger, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle._Vehicle__onActivateAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicle Customization, Vehicles

### Vehicle.Vehicle._Vehicle__onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appearance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicle Customization, Vehicles

### Vehicle.Vehicle._Vehicle__onCreateAppearanceComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### Vehicle.Vehicle._Vehicle__onVehicleDeath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle._Vehicle__onVehicleInfoAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle._Vehicle__resetAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicle Customization, Vehicles

### Vehicle.Vehicle._Vehicle__setDamageStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### Vehicle.Vehicle._Vehicle__showDynamicCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### Vehicle.Vehicle._Vehicle__showStaticCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### Vehicle.Vehicle._Vehicle__startWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### Vehicle.Vehicle._Vehicle__stopExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle._Vehicle__stopWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### Vehicle.Vehicle._Vehicle__updateCachedStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle._Vehicle__updateModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, addedExtras, removedExtras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle._isDestructibleMayBeBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.activeGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.addCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Camera and View, Vehicles

### Vehicle.Vehicle.addModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### Vehicle.Vehicle.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, Vehicles

### Vehicle.Vehicle.calcMaxComponentIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### Vehicle.Vehicle.cameraTargetMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Camera and View, Vehicles

### Vehicle.Vehicle.changeVehicleExtrasSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraName, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.collideSegmentExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startPoint, endPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Localization and Text, Vehicles

### Vehicle.Vehicle.confirmTurretDetachment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Turrets and Guns, Vehicles

### Vehicle.Vehicle.deferredRespawnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleObj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.delModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### Vehicle.Vehicle.drawEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.dualGunIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Events and Handlers, Vehicles

### Vehicle.Vehicle.getAimParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.getBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.getDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.getExtraHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Localization and Text, Vehicles

### Vehicle.Vehicle.getGunBurstParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.getMasterVehID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.getMatinfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex, matKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.getOptionalDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

### Vehicle.Vehicle.getServerGunAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Client-Server Communication, Vehicles

### Vehicle.Vehicle.getSiegeSwitchTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.getSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### Vehicle.Vehicle.getStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.getVehicleMechanicComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### Vehicle.Vehicle.getVseContextInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contextName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Localization and Text, Vehicles

### Vehicle.Vehicle.hasMovingFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.hasSpeedometer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### Vehicle.Vehicle.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.isEnteringWorld

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.isMainMultiGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.isOnFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.isPitchHullAimingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Aiming and Accuracy, Vehicles

### Vehicle.Vehicle.isPlayerTeam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.isPostmortemViewPointDefined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### Vehicle.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### Vehicle.Vehicle.isTurretDetached

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Turrets and Guns, Vehicles

### Vehicle.Vehicle.isTurretDetachmentConfirmationNeeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Turrets and Guns, Vehicles

### Vehicle.Vehicle.isTurretMarkedForDetachment

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Turrets and Guns, Vehicles

### Vehicle.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.label

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Damage and Destruction, Vehicles

### Vehicle.Vehicle.notifyInputKeysDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, movementDir, rotationDir, handbrakeFired)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Events and Handlers, Controls and Input, Vehicles

### Vehicle.Vehicle.onActiveDualGunChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dualGunIndex, switchTimes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.onArenaDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Vehicles

### Vehicle.Vehicle.onDebuffEffectApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, applied)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### Vehicle.Vehicle.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Damage and Destruction, Vehicles

### Vehicle.Vehicle.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### Vehicle.Vehicle.onDynamicComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### Vehicle.Vehicle.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.onExtraHitted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.onHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Damage and Destruction, Vehicles

### Vehicle.Vehicle.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.onPushed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, z)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.onStaticCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.onVehiclePickup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.quickShellChangerIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### Vehicle.Vehicle.refreshNationalVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### Vehicle.Vehicle.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.removeCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Camera and View, Vehicles

### Vehicle.Vehicle.removeEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.resetProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.respawnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.set_burnoutLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.set_crewCompactDescrs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles

### Vehicle.Vehicle.set_customRoleSlotTypeId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.set_damageStickers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### Vehicle.Vehicle.set_disabledSwitches

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.set_dotEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### Vehicle.Vehicle.set_engineMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### Vehicle.Vehicle.set_enhancements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.set_gunAnglesPacked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.set_health

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Damage and Destruction, Vehicles

### Vehicle.Vehicle.set_isBlockingCapture

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.set_isCrewActive

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles

### Vehicle.Vehicle.set_isHidden

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.set_isSpeedCapturing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### Vehicle.Vehicle.set_isStrafing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.set_onRespawnReloadTimeFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _None)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.set_perks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles

### Vehicle.Vehicle.set_perksRibbonNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, Events and Handlers, Vehicles

### Vehicle.Vehicle.set_postmortemViewPointName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### Vehicle.Vehicle.set_publicInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.set_publicStateModifiers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.set_quickShellChangerFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### Vehicle.Vehicle.set_remoteCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Vehicles

### Vehicle.Vehicle.set_setups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.set_setupsIndexes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.set_siegeState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.set_steeringAngles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.set_stunInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.set_vehPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Progression and Economy, Vehicles

### Vehicle.Vehicle.set_wheelsScroll

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.set_wheelsState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.showAmmoBayEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### Vehicle.Vehicle.showCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### Vehicle.Vehicle.showDamageFromExplosion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Vehicles

### Vehicle.Vehicle.showDamageFromShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Damage and Destruction, Vehicles

### Vehicle.Vehicle.showRammingEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, speedDiff, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### Vehicle.Vehicle.showShooting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.showSplashHitEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectsIndex, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### Vehicle.Vehicle.showVehicleCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### Vehicle.Vehicle.speedInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### Vehicle.Vehicle.startGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.startVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.stopGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.stopVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.turnoffThrottle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.twinGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.typeCompDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.updateLaserSight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isTakesAim, beamMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.updateStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.updateTimeBetweenShots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.wheelsScrollFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.wheelsScrollSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.wheelsSteeringFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.Vehicle.wheelsSteeringSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.Vehicle"
}

**Additional Topics:** Vehicles

### Vehicle.VehicleMechanicKeys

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

**Additional Topics:** Vehicles

### Vehicle.VehiclePickupComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "MAX_ANGLE_DEVIATION", 
    "MAX_LIFETIME", 
    "appearance"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### Vehicle.VehiclePickupComponent.appearance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle.VehiclePickupComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### Vehicle._FET

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 88, 
  "attribute_names": [
    "DAMAGE_LOG_SUMMARY", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "ENEMY_DAMAGED_DEVICE_PLAYER", 
    "ENEMY_DAMAGED_HP_PLAYER", 
    "ENEMY_SECTOR_CAPTURED", 
    "ENTITY_IN_FOCUS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_VEHICLE_DAMAGES_DEVICES", 
    "ILLUMINATION_FLARE_SPOTTED_MARKER", 
    "INSPIRE_ASSIST", 
    "LS_GAMEPLAY_ACTION", 
    "LS_NO_HIT", 
    "MINIMAP_MARK_BASE", 
    "MINIMAP_MARK_CELL", 
    "MINIMAP_MARK_OBJECTIVE", 
    "MINIMAP_MARK_POSITION", 
    "MINIMAP_SHOW_MARKER", 
    "PLAYER_ASSIST_TO_KILL_ENEMY", 
    "PLAYER_ASSIST_TO_STUN_ENEMY", 
    "PLAYER_BLOCKED_CAPTURE", 
    "PLAYER_CAPTURED_BASE", 
    "PLAYER_DAMAGED_DEVICE_ENEMY", 
    "PLAYER_DAMAGED_HP_ENEMY", 
    "PLAYER_DROPPED_CAPTURE", 
    "PLAYER_KILLED_ENEMY", 
    "PLAYER_SPOTTED_ENEMY", 
    "PLAYER_STUN_ENEMIES", 
    "PLAYER_USED_ARMOR", 
    "POSTMORTEM_SUMMARY", 
    "SHOW_VEHICLE_DAMAGES_DEVICES", 
    "SMOKE_ASSIST", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "VEHICLE_ACTIVE_GUN_CHANGED", 
    "VEHICLE_AGGRESSIVE_DETECTION", 
    "VEHICLE_ALLY_SUPPORT", 
    "VEHICLE_AOE_HEAL", 
    "VEHICLE_AOE_INSPIRE", 
    "VEHICLE_ARMOR_MISSED", 
    "VEHICLE_ARMOR_PIERCED", 
    "VEHICLE_ARMOR_SCREEN_BLOCKED", 
    "VEHICLE_ATTRS_CHANGED", 
    "VEHICLE_BERSERK", 
    "VEHICLE_CONCENTRATION", 
    "VEHICLE_CRITICAL_HIT", 
    "VEHICLE_CRITICAL_HIT_CHASSIS", 
    "VEHICLE_CRITICAL_HIT_CHASSIS_PIERCED", 
    "VEHICLE_CUSTOM_MARKER", 
    "VEHICLE_DEAD", 
    "VEHICLE_DEBUFF", 
    "VEHICLE_DETECTED", 
    "VEHICLE_FAST_RECHARGE", 
    "VEHICLE_FRONTLINE_REGENERATION_KIT_ACTIVE", 
    "VEHICLE_FRONTLINE_STEALTH_RADAR_ACTIVE", 
    "VEHICLE_HAS_AMMO", 
    "VEHICLE_HEALTH", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_HEAL_POINT", 
    "VEHICLE_HIT", 
    "VEHICLE_HUNTER", 
    "VEHICLE_INSPIRE", 
    "VEHICLE_JUGGERNAUT", 
    "VEHICLE_MARCH", 
    "VEHICLE_PASSIVE_ENGINEERING", 
    "VEHICLE_POINT_RECON", 
    "VEHICLE_RECOVERY_CANCELED", 
    "VEHICLE_RECOVERY_KEY_PRESSED", 
    "VEHICLE_RECOVERY_STATE_UPDATE", 
    "VEHICLE_RED_LINE", 
    "VEHICLE_REPAIR_POINT", 
    "VEHICLE_RICOCHET", 
    "VEHICLE_RISKY_ATTACK_BUFF", 
    "VEHICLE_RISKY_ATTACK_HEAL", 
    "VEHICLE_SHOW_MARKER", 
    "VEHICLE_SHOW_MESSAGE", 
    "VEHICLE_SIGHT_POINTER_SPOTTED", 
    "VEHICLE_SNIPER", 
    "VEHICLE_STUN", 
    "VEHICLE_SURE_SHOT", 
    "VEHICLE_TRACK_BLOCKED", 
    "VEHICLE_VISIBILITY_CHANGED", 
    "VEHICLE_WHEEL_BLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### Vehicle._Vector4Provider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_v", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### Vehicle._Vector4Provider.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle._Vector4Provider"
}

**Additional Topics:** Vehicles

### Vehicle._VehicleSpeedProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_VehicleSpeedProvider__value", 
    "reset", 
    "set", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### Vehicle._VehicleSpeedProvider.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle._VehicleSpeedProvider"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### Vehicle._VehicleSpeedProvider.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, val)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Vehicle._VehicleSpeedProvider"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### Vehicle._VehicleSpeedProvider.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicle._VehicleSpeedProvider"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### Vehicle._logVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (logger, msg, vID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### Vehicle._logger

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

**Additional Topics:** Logging and Diagnostics, Vehicles

### Vehicle._stripVehCompDescrIfRoaming

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### Vehicle.createVehicleEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

### Vehicle.createWheelFilters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### Vehicle.decodeGunAngles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (code, pitchLimits)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### Vehicle.getMatinfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleEntity, partIndex, matKind, isWheeledVehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### Vehicle.getVehicleDescrMechanicParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### Vehicle.getVehicleMechanicComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### Vehicle.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### Vehicle.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Timers and Scheduling, Vehicles

### Vehicle.resolveShotPrefabEffect

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prefabEffIndex, hitType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Vehicles

## Relationships

- Vehicle - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- Vehicle - **IMPORTS** -> AreaDestructibles (Runtime module namespace reference)
- Vehicle.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Vehicle - **IMPORTS** -> functools (Runtime module namespace reference)
- Vehicle - **IMPORTS** -> random (Runtime module namespace reference)
- Vehicle.GunInfoAssembler - **INHERITS** -> vehicle_systems.components.vehicle_assembly_manager.Assembler (Runtime class __bases__)
- Vehicle.GunInfoAssembler - **DECLARES_METHOD** -> Vehicle.GunInfoAssembler.checkSlotMarker (Runtime class dictionary)
- Vehicle.GunInfoAssembler - **DECLARES_METHOD** -> Vehicle.GunInfoAssembler.update (Runtime class dictionary)
- Vehicle.GunInfoAssembler - **DECLARES_METHOD** -> Vehicle.GunInfoAssembler._isStorageRequired (Runtime class dictionary)
- Vehicle.GunInfoAssembler - **DECLARES_METHOD** -> Vehicle.GunInfoAssembler.assemble (Runtime class dictionary)
- Vehicle.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Vehicle.ReprInjector - **DECLARES_METHOD** -> Vehicle.ReprInjector.simple (Runtime class dictionary)
- Vehicle.ReprInjector - **DECLARES_METHOD** -> Vehicle.ReprInjector.withParent (Runtime class dictionary)
- Vehicle.BWEntitiyComponentTracker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Vehicle.BWEntitiyComponentTracker - **DECLARES_METHOD** -> Vehicle.BWEntitiyComponentTracker.onDynamicComponentDestroyed (Runtime class dictionary)
- Vehicle.BWEntitiyComponentTracker - **DECLARES_METHOD** -> Vehicle.BWEntitiyComponentTracker.onDynamicComponentCreated (Runtime class dictionary)
- Vehicle.DebuffInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- Vehicle.DebuffInfo - **DECLARES_METHOD** -> Vehicle.DebuffInfo._make (Runtime class dictionary)
- Vehicle.DebuffInfo - **DECLARES_METHOD** -> Vehicle.DebuffInfo._replace (Runtime class dictionary)
- Vehicle.DebuffInfo - **DECLARES_METHOD** -> Vehicle.DebuffInfo._asdict (Runtime class dictionary)
- Vehicle.DebuffInfo - **DECLARES_PROPERTY** -> Vehicle.DebuffInfo.duration (Runtime property descriptor)
- Vehicle.DebuffInfo - **DECLARES_PROPERTY** -> Vehicle.DebuffInfo.animated (Runtime property descriptor)
- Vehicle.GAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- Vehicle.VehiclePickupComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Vehicle.VehiclePickupComponent - **DECLARES_PROPERTY** -> Vehicle.VehiclePickupComponent.appearance (Runtime property descriptor)
- Vehicle.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Vehicle.SoundStartParam - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- Vehicle.SoundStartParam - **DECLARES_PROPERTY** -> Vehicle.SoundStartParam.name (Runtime property descriptor)
- Vehicle.SoundStartParam - **DECLARES_METHOD** -> Vehicle.SoundStartParam._make (Runtime class dictionary)
- Vehicle.SoundStartParam - **DECLARES_PROPERTY** -> Vehicle.SoundStartParam.value (Runtime property descriptor)
- Vehicle.SoundStartParam - **DECLARES_METHOD** -> Vehicle.SoundStartParam._replace (Runtime class dictionary)
- Vehicle.SoundStartParam - **DECLARES_METHOD** -> Vehicle.SoundStartParam._asdict (Runtime class dictionary)
- Vehicle.ISpecialSoundCtrl - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- Vehicle.ISpecialSoundCtrl - **DECLARES_METHOD** -> Vehicle.ISpecialSoundCtrl.setPlayerVehicle (Runtime class dictionary)
- Vehicle.ISpecialSoundCtrl - **DECLARES_PROPERTY** -> Vehicle.ISpecialSoundCtrl.specialVoice (Runtime property descriptor)
- Vehicle.ISpecialSoundCtrl - **DECLARES_PROPERTY** -> Vehicle.ISpecialSoundCtrl.arenaMusicSetup (Runtime property descriptor)
- Vehicle.ISpecialSoundCtrl - **DECLARES_METHOD** -> Vehicle.ISpecialSoundCtrl.checkTagForSpecialVoice (Runtime class dictionary)
- Vehicle.ISpecialSoundCtrl - **DECLARES_METHOD** -> Vehicle.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle (Runtime class dictionary)
- Vehicle.ISpecialSoundCtrl - **DECLARES_METHOD** -> Vehicle.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag (Runtime class dictionary)
- Vehicle - **IMPORTS** -> CGF (Runtime module namespace reference)
- Vehicle._Vector4Provider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Vehicle._Vector4Provider - **DECLARES_PROPERTY** -> Vehicle._Vector4Provider.value (Runtime property descriptor)
- Vehicle - **IMPORTS** -> Math (Runtime module namespace reference)
- Vehicle.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Vehicle - **IMPORTS** -> WoT (Runtime module namespace reference)
- Vehicle.TRIGGER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Vehicle._FET - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Vehicle.ShakeReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Vehicle - **IMPORTS** -> vehicle_systems.components.vehicle_variable_storage (Runtime module namespace reference)
- Vehicle._VehicleSpeedProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Vehicle._VehicleSpeedProvider - **DECLARES_METHOD** -> Vehicle._VehicleSpeedProvider.reset (Runtime class dictionary)
- Vehicle._VehicleSpeedProvider - **DECLARES_METHOD** -> Vehicle._VehicleSpeedProvider.set (Runtime class dictionary)
- Vehicle._VehicleSpeedProvider - **DECLARES_PROPERTY** -> Vehicle._VehicleSpeedProvider.value (Runtime property descriptor)
- Vehicle - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- Vehicle.Vehicle - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- Vehicle.Vehicle - **INHERITS** -> cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- Vehicle.Vehicle - **INHERITS** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_remoteCamera (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.show (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.stopGUIVisual (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_PROPERTY** -> Vehicle.Vehicle.hasSpeedometer (Runtime property descriptor)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.showDamageFromShot (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.resetProperties (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_dotEffect (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.getMasterVehID (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_PROPERTY** -> Vehicle.Vehicle.speedInfo (Runtime property descriptor)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.showSplashHitEffect (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.onExtraHitted (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_health (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_enhancements (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.showCollisionEffect (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.startGUIVisual (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.getSpeed (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_engineMode (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.getStunInfo (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_PROPERTY** -> Vehicle.Vehicle.isPlayerTeam (Runtime property descriptor)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.reload (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_publicInfo (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_perks (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_vehPostProgression (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.showRammingEffect (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_PROPERTY** -> Vehicle.Vehicle.isMainMultiGun (Runtime property descriptor)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_damageStickers (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.collideSegmentExt (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_PROPERTY** -> Vehicle.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.onVehiclePickup (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_PROPERTY** -> Vehicle.Vehicle.label (Runtime property descriptor)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.getDescr (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_setupsIndexes (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_PROPERTY** -> Vehicle.Vehicle.twinGunIndexes (Runtime property descriptor)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_setups (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.addModel (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.onStaticCollision (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.getVseContextInstance (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_stunInfo (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.respawnVehicle (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_burnoutLevel (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_disabledSwitches (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_isCrewActive (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_wheelsScroll (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.turnoffThrottle (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_PROPERTY** -> Vehicle.Vehicle.isTurretDetached (Runtime property descriptor)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.getMatinfo (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.getAimParams (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.getExtraHitPoint (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.onEnterWorld (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_PROPERTY** -> Vehicle.Vehicle.maxHealth (Runtime property descriptor)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_isStrafing (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.delModel (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.getServerGunAngles (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_PROPERTY** -> Vehicle.Vehicle.hasMovingFlags (Runtime property descriptor)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.isAlive (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.stopVisual (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.removeCameraCollider (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_PROPERTY** -> Vehicle.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.showShooting (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_PROPERTY** -> Vehicle.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.startVisual (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_PROPERTY** -> Vehicle.Vehicle.dualGunIndex (Runtime property descriptor)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_PROPERTY** -> Vehicle.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.onArenaDestroyed (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.onPushed (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.isOnFire (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_steeringAngles (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.onHealthChanged (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.updateStunInfo (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_siegeState (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_PROPERTY** -> Vehicle.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.addCameraCollider (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_PROPERTY** -> Vehicle.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.getGunBurstParams (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_PROPERTY** -> Vehicle.Vehicle.isScout (Runtime property descriptor)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_PROPERTY** -> Vehicle.Vehicle.activeGunIndexes (Runtime property descriptor)
- Vehicle.Vehicle - **DECLARES_PROPERTY** -> Vehicle.Vehicle.isWheeledTech (Runtime property descriptor)
- Vehicle.Vehicle - **DECLARES_PROPERTY** -> Vehicle.Vehicle.typeCompDescr (Runtime property descriptor)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_isHidden (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_wheelsState (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_PROPERTY** -> Vehicle.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_PROPERTY** -> Vehicle.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.refreshNationalVoice (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_PROPERTY** -> Vehicle.Vehicle.events (Runtime property descriptor)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.updateLaserSight (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.removeEdge (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_PROPERTY** -> Vehicle.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.getBounds (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_PROPERTY** -> Vehicle.Vehicle.battleModifiers (Runtime property descriptor)
- Vehicle.Vehicle - **DECLARES_PROPERTY** -> Vehicle.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.drawEdge (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_PROPERTY** -> Vehicle.Vehicle.isEnteringWorld (Runtime property descriptor)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.onLeaveWorld (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.onDestroy (Runtime class dictionary)
- Vehicle.Vehicle - **DECLARES_METHOD** -> Vehicle.Vehicle.getOptionalDevices (Runtime class dictionary)
- Vehicle.TankSoundObjectsIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Vehicle.ArmorHitPlacement - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- Vehicle.ArmorHitPlacement - **DECLARES_PROPERTY** -> Vehicle.ArmorHitPlacement.name (Runtime property descriptor)
- Vehicle - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- Vehicle.DamageFromShotDecoder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Vehicle.DamageFromShotDecoder - **DECLARES_METHOD** -> Vehicle.DamageFromShotDecoder.getPartIndexByNetworkID (Runtime class dictionary)
- Vehicle.DamageFromShotDecoder - **DECLARES_METHOD** -> Vehicle.DamageFromShotDecoder.parseDamageStickerHitPoint (Runtime class dictionary)
- Vehicle.DamageFromShotDecoder - **DECLARES_METHOD** -> Vehicle.DamageFromShotDecoder.parseHitPoints (Runtime class dictionary)
- Vehicle.DamageFromShotDecoder - **DECLARES_METHOD** -> Vehicle.DamageFromShotDecoder.ShotPoint (Runtime class dictionary)
- Vehicle.DamageFromShotDecoder - **DECLARES_METHOD** -> Vehicle.DamageFromShotDecoder.encodeHitPoint (Runtime class dictionary)
- Vehicle.DamageFromShotDecoder - **DECLARES_METHOD** -> Vehicle.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint (Runtime class dictionary)
- Vehicle.DamageFromShotDecoder - **DECLARES_METHOD** -> Vehicle.DamageFromShotDecoder.collideHitPoint (Runtime class dictionary)
- Vehicle.DamageFromShotDecoder - **DECLARES_METHOD** -> Vehicle.DamageFromShotDecoder.hasDamaged (Runtime class dictionary)
- Vehicle.DamageFromShotDecoder - **DECLARES_METHOD** -> Vehicle.DamageFromShotDecoder.parseHitPoint (Runtime class dictionary)
- Vehicle.DamageFromShotDecoder - **DECLARES_METHOD** -> Vehicle.DamageFromShotDecoder.getPartName (Runtime class dictionary)
- Vehicle.DamageFromShotDecoder - **DECLARES_METHOD** -> Vehicle.DamageFromShotDecoder.convertDynCollisionToParentCtx (Runtime class dictionary)
- Vehicle.DamageFromShotDecoder - **DECLARES_METHOD** -> Vehicle.DamageFromShotDecoder.convertComponentIndex (Runtime class dictionary)
- Vehicle - **IMPORTS** -> typing (Runtime module namespace reference)
- Vehicle - **IMPORTS** -> vehicle_systems.vehicle_composition (Runtime module namespace reference)
- Vehicle.VEHICLE_HIT_EFFECT - **DECLARES_METHOD** -> Vehicle.VEHICLE_HIT_EFFECT.getEffectGroup (Runtime class dictionary)
- Vehicle - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- Vehicle.ArenaCameraSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- Vehicle.ArenaCameraSystem - **DECLARES_METHOD** -> Vehicle.ArenaCameraSystem.update (Runtime class dictionary)
- Vehicle.ArenaCameraSystem - **DECLARES_METHOD** -> Vehicle.ArenaCameraSystem.onCameraRemoved (Runtime class dictionary)
- Vehicle.ArenaCameraSystem - **DECLARES_METHOD** -> Vehicle.ArenaCameraSystem.getCameraTransform (Runtime class dictionary)
- Vehicle.ArenaCameraSystem - **DECLARES_METHOD** -> Vehicle.ArenaCameraSystem.onCameraAdded (Runtime class dictionary)
- Vehicle - **IMPORTS** -> gui.battle_control.vehicle_getter (Runtime module namespace reference)
- Vehicle - **IMPORTS** -> DestructiblesCache (Runtime module namespace reference)
- Vehicle - **IMPORTS** -> InstantStatuses (Runtime module namespace reference)
- Vehicle.TankPartIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Vehicle.TankPartIndexes - **DECLARES_METHOD** -> Vehicle.TankPartIndexes.getName (Runtime class dictionary)
- Vehicle - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- Vehicle.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- Vehicle.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- Vehicle.List - **DECLARES_METHOD** -> Vehicle.List._gorg (Runtime class dictionary)
- Vehicle.StubCollisionComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Vehicle.StubCollisionComponent - **DECLARES_METHOD** -> Vehicle.StubCollisionComponent.hasAttachment (Runtime class dictionary)
- Vehicle.StubCollisionComponent - **DECLARES_PROPERTY** -> Vehicle.StubCollisionComponent.spaceID (Runtime property descriptor)
- Vehicle.StubCollisionComponent - **DECLARES_PROPERTY** -> Vehicle.StubCollisionComponent.partIndices (Runtime property descriptor)
- Vehicle.StubCollisionComponent - **DECLARES_METHOD** -> Vehicle.StubCollisionComponent.collideWorldRecursively (Runtime class dictionary)
- Vehicle.StubCollisionComponent - **DECLARES_METHOD** -> Vehicle.StubCollisionComponent.getPartTransformProvider (Runtime class dictionary)
- Vehicle.StubCollisionComponent - **DECLARES_METHOD** -> Vehicle.StubCollisionComponent.getPartTransform (Runtime class dictionary)
- Vehicle.StubCollisionComponent - **DECLARES_METHOD** -> Vehicle.StubCollisionComponent.getPartGameObject (Runtime class dictionary)
- Vehicle.StubCollisionComponent - **DECLARES_METHOD** -> Vehicle.StubCollisionComponent.collideLocalPoint (Runtime class dictionary)
- Vehicle.StubCollisionComponent - **DECLARES_METHOD** -> Vehicle.StubCollisionComponent.collideWorld (Runtime class dictionary)
- Vehicle.StubCollisionComponent - **DECLARES_METHOD** -> Vehicle.StubCollisionComponent.getParentPartIndex (Runtime class dictionary)
- Vehicle.StubCollisionComponent - **DECLARES_METHOD** -> Vehicle.StubCollisionComponent.collideAllWorld (Runtime class dictionary)
- Vehicle.StubCollisionComponent - **DECLARES_PROPERTY** -> Vehicle.StubCollisionComponent.maxStaticPartIndex (Runtime property descriptor)
- Vehicle.StubCollisionComponent - **DECLARES_METHOD** -> Vehicle.StubCollisionComponent.collideLocal (Runtime class dictionary)
- Vehicle.StubCollisionComponent - **DECLARES_METHOD** -> Vehicle.StubCollisionComponent.getPartName (Runtime class dictionary)
- Vehicle.StubCollisionComponent - **DECLARES_METHOD** -> Vehicle.StubCollisionComponent.collideLocalRecursively (Runtime class dictionary)
- Vehicle.StubCollisionComponent - **DECLARES_METHOD** -> Vehicle.StubCollisionComponent.getBoundingBox (Runtime class dictionary)
- Vehicle.StubCollisionComponent - **DECLARES_METHOD** -> Vehicle.StubCollisionComponent.setOnAttachmentsUpdated (Runtime class dictionary)
- Vehicle.StubCollisionComponent - **DECLARES_METHOD** -> Vehicle.StubCollisionComponent.getColliderID (Runtime class dictionary)
- Vehicle.StubCollisionComponent - **DECLARES_METHOD** -> Vehicle.StubCollisionComponent.collideShape (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_PROPERTY** -> Vehicle.IBattleSessionProvider.dynamic (Runtime property descriptor)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_PROPERTY** -> Vehicle.IBattleSessionProvider.battleCache (Runtime property descriptor)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_PROPERTY** -> Vehicle.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.start (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.exit (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_PROPERTY** -> Vehicle.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.stop (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_PROPERTY** -> Vehicle.IBattleSessionProvider.shared (Runtime property descriptor)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_PROPERTY** -> Vehicle.IBattleSessionProvider.invitations (Runtime property descriptor)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.getCtx (Runtime class dictionary)
- Vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> Vehicle.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- Vehicle.IAppearanceCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Vehicle.IAppearanceCache - **DECLARES_METHOD** -> Vehicle.IAppearanceCache.unloadResources (Runtime class dictionary)
- Vehicle.IAppearanceCache - **DECLARES_METHOD** -> Vehicle.IAppearanceCache.loadResources (Runtime class dictionary)
- Vehicle.IAppearanceCache - **DECLARES_METHOD** -> Vehicle.IAppearanceCache.stopLoading (Runtime class dictionary)
- Vehicle.IAppearanceCache - **DECLARES_METHOD** -> Vehicle.IAppearanceCache.clear (Runtime class dictionary)
- Vehicle.IAppearanceCache - **DECLARES_METHOD** -> Vehicle.IAppearanceCache.removeAppearance (Runtime class dictionary)
- Vehicle.IAppearanceCache - **DECLARES_METHOD** -> Vehicle.IAppearanceCache.getAppearance (Runtime class dictionary)
- Vehicle.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> Vehicle.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- Vehicle.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> Vehicle.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- Vehicle.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> Vehicle.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- Vehicle.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- Vehicle.StunInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- Vehicle.StunInfo - **DECLARES_PROPERTY** -> Vehicle.StunInfo.totalTime (Runtime property descriptor)
- Vehicle.StunInfo - **DECLARES_METHOD** -> Vehicle.StunInfo._make (Runtime class dictionary)
- Vehicle.StunInfo - **DECLARES_METHOD** -> Vehicle.StunInfo._replace (Runtime class dictionary)
- Vehicle.StunInfo - **DECLARES_METHOD** -> Vehicle.StunInfo._asdict (Runtime class dictionary)
- Vehicle.StunInfo - **DECLARES_PROPERTY** -> Vehicle.StunInfo.startTime (Runtime property descriptor)
- Vehicle.StunInfo - **DECLARES_PROPERTY** -> Vehicle.StunInfo.duration (Runtime property descriptor)
- Vehicle.StunInfo - **DECLARES_PROPERTY** -> Vehicle.StunInfo.endTime (Runtime property descriptor)
- Vehicle.SegmentCollisionResultExt - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- Vehicle.SegmentCollisionResultExt - **DECLARES_PROPERTY** -> Vehicle.SegmentCollisionResultExt.dist (Runtime property descriptor)
- Vehicle.SegmentCollisionResultExt - **DECLARES_METHOD** -> Vehicle.SegmentCollisionResultExt._make (Runtime class dictionary)
- Vehicle.SegmentCollisionResultExt - **DECLARES_METHOD** -> Vehicle.SegmentCollisionResultExt._replace (Runtime class dictionary)
- Vehicle.SegmentCollisionResultExt - **DECLARES_METHOD** -> Vehicle.SegmentCollisionResultExt._asdict (Runtime class dictionary)
- Vehicle.SegmentCollisionResultExt - **DECLARES_PROPERTY** -> Vehicle.SegmentCollisionResultExt.compName (Runtime property descriptor)
- Vehicle.SegmentCollisionResultExt - **DECLARES_PROPERTY** -> Vehicle.SegmentCollisionResultExt.hitAngleCos (Runtime property descriptor)
- Vehicle.SegmentCollisionResultExt - **DECLARES_PROPERTY** -> Vehicle.SegmentCollisionResultExt.matInfo (Runtime property descriptor)
- Vehicle - **IMPORTS** -> physics_shared (Runtime module namespace reference)
- Vehicle - **IMPORTS** -> constants (Runtime module namespace reference)
- Vehicle.DamageZoneType - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- Vehicle.DamageZoneType - **DECLARES_PROPERTY** -> Vehicle.DamageZoneType.name (Runtime property descriptor)
- Vehicle - **IMPORTS** -> logging (Runtime module namespace reference)
- Vehicle.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Vehicle.ISettingsCore - **DECLARES_METHOD** -> Vehicle.ISettingsCore.clearStorages (Runtime class dictionary)
- Vehicle.ISettingsCore - **DECLARES_PROPERTY** -> Vehicle.ISettingsCore.isReady (Runtime property descriptor)
- Vehicle.ISettingsCore - **DECLARES_METHOD** -> Vehicle.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- Vehicle.ISettingsCore - **DECLARES_METHOD** -> Vehicle.ISettingsCore.revertSettings (Runtime class dictionary)
- Vehicle.ISettingsCore - **DECLARES_METHOD** -> Vehicle.ISettingsCore.applySetting (Runtime class dictionary)
- Vehicle.ISettingsCore - **DECLARES_METHOD** -> Vehicle.ISettingsCore.fini (Runtime class dictionary)
- Vehicle.ISettingsCore - **DECLARES_METHOD** -> Vehicle.ISettingsCore.applyStorages (Runtime class dictionary)
- Vehicle.ISettingsCore - **DECLARES_PROPERTY** -> Vehicle.ISettingsCore.interfaceScale (Runtime property descriptor)
- Vehicle.ISettingsCore - **DECLARES_METHOD** -> Vehicle.ISettingsCore.packSettings (Runtime class dictionary)
- Vehicle.ISettingsCore - **DECLARES_METHOD** -> Vehicle.ISettingsCore.isSettingChanged (Runtime class dictionary)
- Vehicle.ISettingsCore - **DECLARES_METHOD** -> Vehicle.ISettingsCore.clear (Runtime class dictionary)
- Vehicle.ISettingsCore - **DECLARES_PROPERTY** -> Vehicle.ISettingsCore.serverSettings (Runtime property descriptor)
- Vehicle.ISettingsCore - **DECLARES_METHOD** -> Vehicle.ISettingsCore.init (Runtime class dictionary)
- Vehicle.ISettingsCore - **DECLARES_METHOD** -> Vehicle.ISettingsCore.previewSetting (Runtime class dictionary)
- Vehicle.ISettingsCore - **DECLARES_METHOD** -> Vehicle.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- Vehicle.ISettingsCore - **DECLARES_METHOD** -> Vehicle.ISettingsCore.getSetting (Runtime class dictionary)
- Vehicle.ISettingsCore - **DECLARES_METHOD** -> Vehicle.ISettingsCore.getApplyMethod (Runtime class dictionary)
- Vehicle.ISettingsCore - **DECLARES_PROPERTY** -> Vehicle.ISettingsCore.storages (Runtime property descriptor)
- Vehicle.ISettingsCore - **DECLARES_PROPERTY** -> Vehicle.ISettingsCore.options (Runtime property descriptor)
- Vehicle.ISettingsCore - **DECLARES_METHOD** -> Vehicle.ISettingsCore.applySettings (Runtime class dictionary)
- Vehicle.ISettingsCore - **DECLARES_METHOD** -> Vehicle.ISettingsCore.confirmChanges (Runtime class dictionary)
- Vehicle.ShotDamageComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Vehicle.BattleAbilitiesComponent - **INHERITS** -> vehicle_systems.entity_components.VehicleComponent (Runtime class __bases__)
- Vehicle.BattleAbilitiesComponent - **DECLARES_METHOD** -> Vehicle.BattleAbilitiesComponent._getEquipmentComp (Runtime class dictionary)
- Vehicle.BattleAbilitiesComponent - **DECLARES_METHOD** -> Vehicle.BattleAbilitiesComponent.set_inspired (Runtime class dictionary)
- Vehicle.BattleAbilitiesComponent - **DECLARES_METHOD** -> Vehicle.BattleAbilitiesComponent._removeInspire (Runtime class dictionary)
- Vehicle.BattleAbilitiesComponent - **DECLARES_METHOD** -> Vehicle.BattleAbilitiesComponent.set_debuff (Runtime class dictionary)
- Vehicle.BattleAbilitiesComponent - **DECLARES_METHOD** -> Vehicle.BattleAbilitiesComponent._removeHealing (Runtime class dictionary)
- Vehicle.BattleAbilitiesComponent - **DECLARES_METHOD** -> Vehicle.BattleAbilitiesComponent._removeHealOverTime (Runtime class dictionary)
- Vehicle.BattleAbilitiesComponent - **DECLARES_METHOD** -> Vehicle.BattleAbilitiesComponent.set_healOverTime (Runtime class dictionary)
- Vehicle.BattleAbilitiesComponent - **DECLARES_METHOD** -> Vehicle.BattleAbilitiesComponent.set_inspiringEffect (Runtime class dictionary)
- Vehicle.BattleAbilitiesComponent - **DECLARES_METHOD** -> Vehicle.BattleAbilitiesComponent.set_healing (Runtime class dictionary)
- Vehicle.BattleAbilitiesComponent - **DECLARES_METHOD** -> Vehicle.BattleAbilitiesComponent.set_healingEffect (Runtime class dictionary)
- Vehicle.BattleAbilitiesComponent - **DECLARES_METHOD** -> Vehicle.BattleAbilitiesComponent.refreshBuffEffects (Runtime class dictionary)
- Vehicle.ATTACK_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Vehicle.ATTACK_REASON - **DECLARES_METHOD** -> Vehicle.ATTACK_REASON.getIndex (Runtime class dictionary)
- Vehicle.ATTACK_REASON - **DECLARES_METHOD** -> Vehicle.ATTACK_REASON.getValue (Runtime class dictionary)
- Vehicle.TransformComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- Vehicle.TransformComponent - **DECLARES_PROPERTY** -> Vehicle.TransformComponent.worldScale (Runtime property descriptor)
- Vehicle.TransformComponent - **DECLARES_PROPERTY** -> Vehicle.TransformComponent.worldPosition (Runtime property descriptor)
- Vehicle.TransformComponent - **DECLARES_PROPERTY** -> Vehicle.TransformComponent.scale (Runtime property descriptor)
- Vehicle.TransformComponent - **DECLARES_PROPERTY** -> Vehicle.TransformComponent.worldRotationYPR (Runtime property descriptor)
- Vehicle.TransformComponent - **DECLARES_PROPERTY** -> Vehicle.TransformComponent.transform (Runtime property descriptor)
- Vehicle.TransformComponent - **DECLARES_PROPERTY** -> Vehicle.TransformComponent.worldTransform (Runtime property descriptor)
- Vehicle.TransformComponent - **DECLARES_PROPERTY** -> Vehicle.TransformComponent.worldRotationPYR (Runtime property descriptor)
- Vehicle.TransformComponent - **DECLARES_PROPERTY** -> Vehicle.TransformComponent.rotationYPR (Runtime property descriptor)
- Vehicle.TransformComponent - **DECLARES_PROPERTY** -> Vehicle.TransformComponent.rotationPYR (Runtime property descriptor)
- Vehicle.TransformComponent - **DECLARES_PROPERTY** -> Vehicle.TransformComponent.position (Runtime property descriptor)
- Vehicle.TransformComponent - **DECLARES_PROPERTY** -> Vehicle.TransformComponent.rotation (Runtime property descriptor)
- Vehicle.TransformComponent - **DECLARES_PROPERTY** -> Vehicle.TransformComponent.worldRotation (Runtime property descriptor)
- Vehicle.TankPartNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Vehicle.TankPartNames - **DECLARES_METHOD** -> Vehicle.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- Vehicle.TankPartNames - **DECLARES_METHOD** -> Vehicle.TankPartNames.getIdx (Runtime class dictionary)
- Vehicle.VehicleAppearanceCacheInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- Vehicle.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> Vehicle.VehicleAppearanceCacheInfo.outfitCD (Runtime property descriptor)
- Vehicle.VehicleAppearanceCacheInfo - **DECLARES_METHOD** -> Vehicle.VehicleAppearanceCacheInfo._make (Runtime class dictionary)
- Vehicle.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> Vehicle.VehicleAppearanceCacheInfo.typeDescr (Runtime property descriptor)
- Vehicle.VehicleAppearanceCacheInfo - **DECLARES_METHOD** -> Vehicle.VehicleAppearanceCacheInfo._replace (Runtime class dictionary)
- Vehicle.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> Vehicle.VehicleAppearanceCacheInfo.entityGameObject (Runtime property descriptor)
- Vehicle.VehicleAppearanceCacheInfo - **DECLARES_METHOD** -> Vehicle.VehicleAppearanceCacheInfo._asdict (Runtime class dictionary)
- Vehicle.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> Vehicle.VehicleAppearanceCacheInfo.forceDynAttachmentLoading (Runtime property descriptor)
- Vehicle.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> Vehicle.VehicleAppearanceCacheInfo.respawnID (Runtime property descriptor)
- Vehicle.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> Vehicle.VehicleAppearanceCacheInfo.health (Runtime property descriptor)
- Vehicle.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> Vehicle.VehicleAppearanceCacheInfo.isTurretDetached (Runtime property descriptor)
- Vehicle.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> Vehicle.VehicleAppearanceCacheInfo.isCrewActive (Runtime property descriptor)
- Vehicle - **IMPORTS** -> weakref (Runtime module namespace reference)
- Vehicle - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- Vehicle - **IMPORTS** -> TriggersManager (Runtime module namespace reference)
- Vehicle - **IMPORTS** -> math (Runtime module namespace reference)
- Vehicle - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- Vehicle - **IMPORTS** -> cgf_modules.game_events (Runtime module namespace reference)
- Vehicle - **IMPORTS** -> Statuses (Runtime module namespace reference)
- Vehicle.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.getCredentials (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.getRegionCode (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.getServerSettings (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_PROPERTY** -> Vehicle.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.isAccountComplete (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.getPeripheryName (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.setCredentials (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.update (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.setServerSettings (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.setAccountComplete (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.getBattlesCount (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.clear (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.getGuiCtx (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- Vehicle.ILobbyContext - **DECLARES_PROPERTY** -> Vehicle.ILobbyContext.collectUiStats (Runtime property descriptor)
- Vehicle.ILobbyContext - **DECLARES_METHOD** -> Vehicle.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)