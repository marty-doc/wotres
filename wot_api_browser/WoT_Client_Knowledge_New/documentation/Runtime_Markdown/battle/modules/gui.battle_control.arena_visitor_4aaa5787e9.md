# gui.battle_control.arena_visitor

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.arena_visitor
- **Objects:** 239
- **Updated:** 2026-12-02 11:03:55

## Objects

### gui.battle_control.arena_visitor

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/arena_visitor.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BattleModifiers", 
    "BattleParams", 
    "BigWorld", 
    "GUI_SETTINGS", 
    "IArenaVisitor", 
    "IClientArenaVisitor", 
    "QUEUE_TYPE", 
    "TEAMS_IN_ARENA", 
    "VISIBILITY", 
    "_ArenaBonusTypeVisitor", 
    "_ArenaExtraDataVisitor", 
    "_ArenaGuiTypeVisitor", 
    "_ArenaModifiersVisitor", 
    "_ArenaTypeSkeleton", 
    "_ArenaTypeVisitor", 
    "_ArenaVehiclesVisitor", 
    "_BONUS_TYPE", 
    "_CAPS", 
    "_ClientArenaSkeleton", 
    "_ClientArenaVisitor", 
    "_GUI_TYPE", 
    "_GUI_TYPE_LABEL", 
    "_PERIOD", 
    "_getClientArena", 
    "absolute_import", 
    "catch_attribute_exception", 
    "createByArena", 
    "createByAvatar", 
    "createSkeleton", 
    "functools", 
    "getArenaImage", 
    "lrange", 
    "typing", 
    "weakref", 
    "win_points"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.BattleModifiers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_BattleModifiers__domain", 
    "_BattleModifiers__id", 
    "_BattleModifiers__makeId", 
    "_BattleModifiers__modifiers", 
    "_BattleModifiers__scope", 
    "_initFromConfig", 
    "_initFromDescr", 
    "clearConstantsModifications", 
    "clearVehicleModifications", 
    "descr", 
    "domain", 
    "get", 
    "getConstantsModification", 
    "getConstantsOriginal", 
    "getVehicleModification", 
    "getVsePlansByAspect", 
    "haveDomain", 
    "haveScope", 
    "id", 
    "retrieveDescr", 
    "scope"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable", 
    "battle_modifiers_common.battle_modifiers.BattleModifiers"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.BattleModifiers._BattleModifiers__makeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.BattleModifiers._initFromConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.arena_visitor.BattleModifiers._initFromDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.BattleModifiers.clearConstantsModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.BattleModifiers.clearVehicleModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_visitor.BattleModifiers.descr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.BattleModifiers.domain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.BattleModifiers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.BattleModifiers.getConstantsModification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.BattleModifiers.getConstantsOriginal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.BattleModifiers.getVehicleModification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_visitor.BattleModifiers.getVsePlansByAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aspect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.BattleModifiers.haveDomain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, domain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.BattleModifiers.haveScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.BattleModifiers.id

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.BattleModifiers.retrieveDescr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.BattleModifiers.scope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.BattleParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 114, 
  "attribute_names": [
    "AIMING_TIME", 
    "ALL", 
    "AMMO_BAY_HEALTH", 
    "ARMOR_DAMAGE_FIRST", 
    "ARMOR_DAMAGE_LAST", 
    "ARMOR_SPALLS_ARMOR_DAMAGE_FIRST", 
    "ARMOR_SPALLS_ARMOR_DAMAGE_LAST", 
    "ARMOR_SPALLS_CONE_ANGLE", 
    "ARMOR_SPALLS_DAMAGE_ABSORPTION", 
    "ARMOR_SPALLS_DEVICE_DAMAGE_FIRST", 
    "ARMOR_SPALLS_DEVICE_DAMAGE_LAST", 
    "ARMOR_SPALLS_IMPACT_RADIUS", 
    "AUTORELOAD_TIME", 
    "AUTO_SHOOT_DISPERSION_PER_SHOT", 
    "AUTO_SHOOT_MAX_SHOT_DISPERSION_FACTOR", 
    "BATTLE_LENGTH", 
    "BK_MAX_SPEED", 
    "BONUS_CAPS_OVERRIDES", 
    "BURST_INTERVAL", 
    "CALIBER_TO_EXPLOSION_RADIUS", 
    "CHANGE_SHELL_TYPE", 
    "CHASSIS_DECALS", 
    "CHASSIS_HEALTH", 
    "CLIP_INTERVAL", 
    "CRYSTAL_REWARDS", 
    "DAMAGE_INTERPOLATION_DIST_FIRST", 
    "DAMAGE_INTERPOLATION_DIST_LAST", 
    "DAMAGE_RANDOMIZATION", 
    "DAMAGE_RANDOMIZATION_TYPE", 
    "DESTRUCTION_EFFECT", 
    "DEVICE_DAMAGE_FIRST", 
    "DEVICE_DAMAGE_LAST", 
    "DIRT_RELEASE_RATE", 
    "DISP_FACTOR_AFTER_SHOT", 
    "DISP_FACTOR_CHASSIS_MOVEMENT", 
    "DISP_FACTOR_CHASSIS_ROTATION", 
    "DISP_FACTOR_TURRET_ROTATION", 
    "DISP_FACTOR_WHILE_GUN_DAMAGED", 
    "DIVING_DESTRUCTION_DELAY", 
    "DYNAMIC", 
    "ENGINE_FIRE_FACTOR", 
    "ENGINE_HEALTH", 
    "ENGINE_POWER", 
    "ENGINE_SOUNDS", 
    "ENV_CHASSIS_DAMAGE", 
    "ENV_HULL_DAMAGE", 
    "ENV_MODULE_DAMAGE_CHANCE", 
    "ENV_TANKMAN_DAMAGE_CHANCE", 
    "EQUIPMENT_COOLDOWN", 
    "EXHAUST_EFFECTS", 
    "FAKE_MODIFIER", 
    "FORCED_RELOAD_TIME", 
    "FUEL_TANK_HEALTH", 
    "FULL_DESTRUCTION_EFFECT", 
    "FWD_FRICTION", 
    "FW_MAX_SPEED", 
    "GOLD_RESERVE_GAINS", 
    "GRAVITY_FACTOR", 
    "GUN_EFFECTS", 
    "GUN_HEALTH", 
    "GUN_MAIN_PREFAB", 
    "GUN_PREFAB_EFFECTS", 
    "GUN_ROTATION_SPEED", 
    "INVISIBILITY_FACTOR_AT_SHOT", 
    "INVISIBILITY_ON_MOVE", 
    "INVISIBILITY_ON_STILL", 
    "MAX_DIRT", 
    "MODE_CREDITS_FACTOR", 
    "NORMALIZATION_ANGLE", 
    "PIERCING_POWER_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_LAST", 
    "PIERCING_POWER_LAST", 
    "PIERCING_POWER_RANDOMIZATION", 
    "PIERCING_POWER_RANDOMIZATION_TYPE", 
    "POSTMORTEM_OVERRIDES", 
    "RADIO_DISTANCE", 
    "RELOAD_TIME", 
    "REPAIR_SPEED", 
    "RICOCHET_ANGLE", 
    "ROOT_PREFABS_MECHANIC_EFFECTS", 
    "ROTATION_SPEED_ON_MOVE", 
    "ROTATION_SPEED_ON_STILL", 
    "SHELL_GRAVITY", 
    "SHELL_SPEED", 
    "SHELL_STUN", 
    "SHOT_DISPERSION_RADIUS", 
    "SHOT_EFFECTS", 
    "SHOT_PREFAB_EFFECTS", 
    "SIDE_FRICTION", 
    "SOUND_NOTIFICATIONS", 
    "STUN_FACTOR_ENGINE_POWER", 
    "STUN_FACTOR_MAX_SPEED", 
    "STUN_FACTOR_TURRET_TRAVERSE", 
    "STUN_FACTOR_VEHICLE_ROTATION_SPEED", 
    "SURVEYING_DEVICE_HEALTH", 
    "TURRET_PRESSURE_DAMAGE", 
    "TURRET_RAMMING_DAMAGE", 
    "TURRET_ROTATION_SPEED", 
    "TURRET_ROTATOR_HEALTH", 
    "TWIN_GUN_RELOAD_TIME", 
    "VEHICLE_AOI_RADIUS", 
    "VEHICLE_HEALTH", 
    "VEHICLE_PRESSURE_DAMAGE", 
    "VEHICLE_RAMMING_DAMAGE", 
    "VISION_MAX_RADIUS", 
    "VISION_MIN_RADIUS", 
    "VISION_RADIUS", 
    "VISION_TIME", 
    "VSE_MODIFIER"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.GUI_SETTINGS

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

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_control.arena_visitor.IArenaVisitor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IArenaVisitor.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IArenaVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "bonus", 
    "clear", 
    "extra", 
    "getArenaBonusType", 
    "getArenaExtraData", 
    "getArenaGuiType", 
    "getArenaIcon", 
    "getArenaModifiers", 
    "getArenaPeriod", 
    "getArenaPeriodAdditionalInfo", 
    "getArenaPeriodEndTime", 
    "getArenaPeriodLength", 
    "getArenaPositions", 
    "getArenaStatistics", 
    "getArenaSubscription", 
    "getArenaType", 
    "getArenaUniqueID", 
    "getArenaVehicles", 
    "getComponentSystem", 
    "getRoundLength", 
    "getTeamSpawnPoints", 
    "getTeamSpawnPointsIterator", 
    "getVehicleCircularAoiRadius", 
    "getVisibilityMaxRadius", 
    "getVisibilityMinRadius", 
    "gui", 
    "hasBattleNotifier", 
    "hasCommendationsMessages", 
    "hasDogTag", 
    "hasDynSquads", 
    "hasGameEndMessage", 
    "hasHealthBar", 
    "hasLiveTags", 
    "hasPlayerGroups", 
    "hasPointsOfInterest", 
    "hasRage", 
    "hasRespawns", 
    "hasW2gtTag", 
    "isArenaFogOfWarEnabled", 
    "isArenaInWaiting", 
    "isArenaLeaveAllowed", 
    "isBattleEndWarningEnabled", 
    "isEnableExternalRespawn", 
    "isSoloTeam", 
    "modifiers", 
    "type", 
    "vehicles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.bonus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.extra

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaExtraData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaPeriodAdditionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaPeriodEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaPeriodLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaPositions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_visitor.IClientArenaVisitor.getComponentSystem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.arena_visitor.IClientArenaVisitor.getRoundLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.getTeamSpawnPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.getTeamSpawnPointsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.getVehicleCircularAoiRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_visitor.IClientArenaVisitor.getVisibilityMaxRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Detection and Visibility, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.getVisibilityMinRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Detection and Visibility, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.gui

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.hasBattleNotifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.hasCommendationsMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.hasDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.hasDynSquads

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.hasGameEndMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.hasHealthBar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.hasLiveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.hasPlayerGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.hasPointsOfInterest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.hasRage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.hasRespawns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.hasW2gtTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.isArenaFogOfWarEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.isArenaInWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.isArenaLeaveAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.isBattleEndWarningEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.arena_visitor.IClientArenaVisitor.isEnableExternalRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.isSoloTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.modifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.IClientArenaVisitor.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor.IClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_visitor.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.arena_visitor.TEAMS_IN_ARENA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ANY_TEAM", 
    "MAX_TEAMS", 
    "MIN_TEAMS"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.VISIBILITY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "MAX_RADIUS", 
    "MIN_RADIUS"
  ], 
  "bases": []
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_bonusType", 
    "_specificOverrides", 
    "canTakeSquadXP", 
    "clear", 
    "hasAnyBonusCap", 
    "hasBattleNotifier", 
    "hasBonusCap", 
    "hasCommendationsMessages", 
    "hasCustomAllyDamageEffect", 
    "hasDestructibleEntities", 
    "hasDogTag", 
    "hasGameEndMessage", 
    "hasHealthBar", 
    "hasInBattleUpgrade", 
    "hasLiveTags", 
    "hasPlayerRanks", 
    "hasPointsOfInterest", 
    "hasRage", 
    "hasSectors", 
    "hasStepRepairPoints", 
    "hasSwitchSetups", 
    "hasW2gtTag", 
    "isDynSquadsSupported", 
    "isFriendlyFireMode", 
    "isSquadSupported"
  ], 
  "bases": [
    "gui.battle_control.arena_visitor.IArenaVisitor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.canTakeSquadXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasAnyBonusCap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *caps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasBattleNotifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasBonusCap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusCap)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasCommendationsMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasCustomAllyDamageEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasDestructibleEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasGameEndMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasHealthBar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasInBattleUpgrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasLiveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasPlayerRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasPointsOfInterest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasRage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasSectors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasStepRepairPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasSwitchSetups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasW2gtTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.isDynSquadsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.isFriendlyFireMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.isSquadSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaBonusTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaExtraDataVisitor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_extra", 
    "clear", 
    "getValue", 
    "isGfHudMechanicEnabled", 
    "isLowLevelBattle", 
    "isMapsInDevelopmentEnabled", 
    "queueType"
  ], 
  "bases": [
    "gui.battle_control.arena_visitor.IArenaVisitor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaExtraDataVisitor.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaExtraDataVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaExtraDataVisitor.getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaExtraDataVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaExtraDataVisitor.isGfHudMechanicEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaExtraDataVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaExtraDataVisitor.isLowLevelBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaExtraDataVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaExtraDataVisitor.isMapsInDevelopmentEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaExtraDataVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaExtraDataVisitor.queueType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor._ArenaExtraDataVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_guiType", 
    "clear", 
    "getLabel", 
    "guiType", 
    "hasLabel", 
    "isBattleChatSupported", 
    "isBattleRoyale", 
    "isEpicBattle", 
    "isEpicRandomBattle", 
    "isEventBattle", 
    "isInEpicRange", 
    "isMapbox", 
    "isMapsTraining", 
    "isNonDesertionArena", 
    "isRandomBattle", 
    "isRankedBattle", 
    "isStrongholdRange", 
    "isTrainingBattle", 
    "isWinback"
  ], 
  "bases": [
    "gui.battle_control.arena_visitor.IArenaVisitor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.guiType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.hasLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isBattleChatSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isBattleRoyale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isEpicRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isEventBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isInEpicRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isMapbox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isMapsTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isNonDesertionArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isRankedBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isStrongholdRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isTrainingBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isWinback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaGuiTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaModifiersVisitor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_modifiers", 
    "_shellData", 
    "clear", 
    "getConstantsModification"
  ], 
  "bases": [
    "gui.battle_control.arena_visitor.IArenaVisitor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaModifiersVisitor.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaModifiersVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaModifiersVisitor.getConstantsModification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaModifiersVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaTypeSkeleton

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "battleCountdownTimerSound", 
    "battleEndWarningAppearTime", 
    "battleEndWarningDuration", 
    "battleEndingSoonTime", 
    "boundingBox", 
    "controlPoints", 
    "flagAbsorptionPoints", 
    "flagSpawnPoints", 
    "gameplayName", 
    "geometryName", 
    "id", 
    "maxTeamsInArena", 
    "minimap", 
    "minimapLayers", 
    "name", 
    "overviewmap", 
    "repairPoints", 
    "resourcePoints", 
    "roundLength", 
    "soloTeamNumbers", 
    "squadTeamNumbers", 
    "teamBasePositions", 
    "teamLowLevelSpawnPoints", 
    "teamSpawnPoints", 
    "vehicleCamouflageKind", 
    "winPointsSettings", 
    "wwmusicSetup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaTypeVisitor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_arenaType", 
    "clear", 
    "getBattleEndWarningAppearTime", 
    "getBattleEndWarningDuration", 
    "getBattleEndingSoonTime", 
    "getBoundingBox", 
    "getControlPoints", 
    "getControlPointsIterator", 
    "getCountdownTimerSound", 
    "getGamePlayName", 
    "getGeometryName", 
    "getID", 
    "getMaxTeamsOnArena", 
    "getMinimapLayers", 
    "getMinimapTexture", 
    "getName", 
    "getOverviewMapTexture", 
    "getSoloTeamNumbers", 
    "getSquadTeamNumbers", 
    "getTeamBasePositions", 
    "getTeamBasePositionsIterator", 
    "getTeamLowLevelSpawnPoints", 
    "getTeamSpawnPoints", 
    "getTeamsOnArenaRange", 
    "getTypeRoundLength", 
    "getVehicleCamouflageKind", 
    "getWWmusicSetup", 
    "getWinPointsCAP", 
    "getWinPointsCosts", 
    "getWinPointsSettings", 
    "isSoloTeam", 
    "isSquadTeam"
  ], 
  "bases": [
    "gui.battle_control.arena_visitor.IArenaVisitor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaTypeVisitor.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getBattleEndWarningAppearTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getBattleEndWarningDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getBattleEndingSoonTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getBoundingBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getControlPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getControlPointsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getCountdownTimerSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getGamePlayName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getGeometryName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getMaxTeamsOnArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getMinimapLayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getMinimapTexture

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Localization and Text

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getOverviewMapTexture

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Graphics and Rendering

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getSoloTeamNumbers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getSquadTeamNumbers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getTeamBasePositions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getTeamBasePositionsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getTeamLowLevelSpawnPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getTeamSpawnPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getTeamsOnArenaRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getTypeRoundLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getVehicleCamouflageKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getWWmusicSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getWinPointsCAP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getWinPointsCosts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaTypeVisitor.getWinPointsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_control.arena_visitor._ArenaTypeVisitor.isSoloTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaTypeVisitor.isSquadTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaTypeVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ArenaVehiclesVisitor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_vehicles", 
    "clear", 
    "getVehicleExtras", 
    "getVehicleInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_visitor.IArenaVisitor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_visitor._ArenaVehiclesVisitor.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaVehiclesVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_visitor._ArenaVehiclesVisitor.getVehicleExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaVehiclesVisitor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_visitor._ArenaVehiclesVisitor.getVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ArenaVehiclesVisitor"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._CAPS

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaSkeleton

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "arenaType", 
    "arenaUniqueID", 
    "battleModifiers", 
    "bonusCapsOverrides", 
    "bonusType", 
    "componentSystem", 
    "extraData", 
    "guiType", 
    "isFogOfWarEnabled", 
    "period", 
    "periodAdditionalInfo", 
    "periodEndTime", 
    "periodLength", 
    "positions", 
    "statistics", 
    "vehicles", 
    "viewPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Animation, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaSkeleton.battleModifiers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaSkeleton"
}

**Additional Topics:** Animation, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 68, 
  "attribute_names": [
    "_arena", 
    "_bonus", 
    "_canSubscribe", 
    "_extra", 
    "_gui", 
    "_modifiers", 
    "_type", 
    "_vehicles", 
    "bonus", 
    "clear", 
    "createByArena", 
    "createSkeleton", 
    "extra", 
    "getArenaBonusCapsOverrides", 
    "getArenaBonusType", 
    "getArenaExtraData", 
    "getArenaGuiType", 
    "getArenaIcon", 
    "getArenaModifiers", 
    "getArenaPeriod", 
    "getArenaPeriodAdditionalInfo", 
    "getArenaPeriodEndTime", 
    "getArenaPeriodLength", 
    "getArenaPositions", 
    "getArenaStatistics", 
    "getArenaSubscription", 
    "getArenaType", 
    "getArenaUniqueID", 
    "getArenaVehicles", 
    "getArenaViewPoints", 
    "getComponentSystem", 
    "getRoundLength", 
    "getTeamSpawnPoints", 
    "getTeamSpawnPointsIterator", 
    "getVehicleCircularAoiRadius", 
    "getVisibilityMaxRadius", 
    "getVisibilityMinRadius", 
    "gui", 
    "hasBattleNotifier", 
    "hasCommendationsMessages", 
    "hasDestructibleEntities", 
    "hasDogTag", 
    "hasDynSquads", 
    "hasGameEndMessage", 
    "hasHealthBar", 
    "hasLiveTags", 
    "hasPlayerGroups", 
    "hasPlayerRanks", 
    "hasPointsOfInterest", 
    "hasRage", 
    "hasRespawns", 
    "hasSectors", 
    "hasStepRepairPoints", 
    "hasW2gtTag", 
    "isArenaFogOfWarEnabled", 
    "isArenaInWaiting", 
    "isArenaLeaveAllowed", 
    "isBattleEndWarningEnabled", 
    "isEnableExternalRespawn", 
    "isSoloTeam", 
    "modifiers", 
    "type", 
    "vehicles"
  ], 
  "bases": [
    "skeletons.gui.battle_session.IClientArenaVisitor"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.bonus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.createByArena

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.createSkeleton

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Animation, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.extra

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaBonusCapsOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaExtraData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaPeriodAdditionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaPeriodEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaPeriodLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaPositions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaViewPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables

### gui.battle_control.arena_visitor._ClientArenaVisitor.getComponentSystem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.arena_visitor._ClientArenaVisitor.getRoundLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.getTeamSpawnPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.getTeamSpawnPointsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.getVehicleCircularAoiRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_visitor._ClientArenaVisitor.getVisibilityMaxRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Detection and Visibility, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.getVisibilityMinRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Detection and Visibility, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.gui

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasBattleNotifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasCommendationsMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasDestructibleEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasDynSquads

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasGameEndMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasHealthBar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasLiveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasPlayerGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasPlayerRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasPointsOfInterest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasRage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasRespawns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasSectors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasStepRepairPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.hasW2gtTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.isArenaFogOfWarEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.isArenaInWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.isArenaLeaveAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.isBattleEndWarningEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.arena_visitor._ClientArenaVisitor.isEnableExternalRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.isSoloTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.modifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._ClientArenaVisitor.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_visitor._ClientArenaVisitor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_visitor._GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._GUI_TYPE_LABEL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "LABELS"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._PERIOD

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor._getClientArena

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (avatar=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.catch_attribute_exception

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, XML and Game Configuration

### gui.battle_control.arena_visitor.createByArena

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arena=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.createByAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (avatar=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.createSkeleton

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaType=, guiType=0, bonusType=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.getArenaImage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_visitor.lrange

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

## Relationships

- gui.battle_control.arena_visitor.IClientArenaVisitor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_PROPERTY** -> gui.battle_control.arena_visitor.IClientArenaVisitor.extra (Runtime property descriptor)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.hasDogTag (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaPositions (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaPeriod (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.hasHealthBar (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.getVisibilityMaxRadius (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_PROPERTY** -> gui.battle_control.arena_visitor.IClientArenaVisitor.gui (Runtime property descriptor)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaPeriodAdditionalInfo (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.isEnableExternalRespawn (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.getRoundLength (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.getTeamSpawnPoints (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.getTeamSpawnPointsIterator (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaUniqueID (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.hasW2gtTag (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaBonusType (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.hasCommendationsMessages (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_PROPERTY** -> gui.battle_control.arena_visitor.IClientArenaVisitor.type (Runtime property descriptor)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaGuiType (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.hasDynSquads (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaVehicles (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.getVehicleCircularAoiRadius (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaSubscription (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_PROPERTY** -> gui.battle_control.arena_visitor.IClientArenaVisitor.bonus (Runtime property descriptor)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaPeriodEndTime (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaExtraData (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.hasBattleNotifier (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.getVisibilityMinRadius (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.hasRespawns (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.hasLiveTags (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.isArenaInWaiting (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_PROPERTY** -> gui.battle_control.arena_visitor.IClientArenaVisitor.modifiers (Runtime property descriptor)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaType (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.isSoloTeam (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.isArenaLeaveAllowed (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaStatistics (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_PROPERTY** -> gui.battle_control.arena_visitor.IClientArenaVisitor.vehicles (Runtime property descriptor)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.isBattleEndWarningEnabled (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaModifiers (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.hasGameEndMessage (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaPeriodLength (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.isArenaFogOfWarEnabled (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.hasPlayerGroups (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.getComponentSystem (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.hasPointsOfInterest (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.hasRage (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.getArenaIcon (Runtime class dictionary)
- gui.battle_control.arena_visitor.IClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IClientArenaVisitor.clear (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeSkeleton - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_visitor.BattleParams - **INHERITS** -> future.types.newobject.newobject (Runtime class __bases__)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **INHERITS** -> gui.battle_control.arena_visitor.IArenaVisitor (Runtime class __bases__)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getTeamBasePositions (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getBattleEndingSoonTime (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getTeamSpawnPoints (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getGeometryName (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getID (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getCountdownTimerSound (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.clear (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getMinimapLayers (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getWinPointsCosts (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getWinPointsSettings (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getOverviewMapTexture (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getTeamBasePositionsIterator (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getSoloTeamNumbers (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getBattleEndWarningAppearTime (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getTeamLowLevelSpawnPoints (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getSquadTeamNumbers (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.isSquadTeam (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getMaxTeamsOnArena (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getBoundingBox (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getMinimapTexture (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getBattleEndWarningDuration (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getWinPointsCAP (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getTeamsOnArenaRange (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getControlPoints (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getVehicleCamouflageKind (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getControlPointsIterator (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getTypeRoundLength (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getWWmusicSetup (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.isSoloTeam (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getGamePlayName (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaTypeVisitor.getName (Runtime class dictionary)
- gui.battle_control.arena_visitor - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.arena_visitor - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.arena_visitor._ClientArenaSkeleton - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_visitor._ClientArenaSkeleton - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaSkeleton.battleModifiers (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaExtraDataVisitor - **INHERITS** -> gui.battle_control.arena_visitor.IArenaVisitor (Runtime class __bases__)
- gui.battle_control.arena_visitor._ArenaExtraDataVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaExtraDataVisitor.isMapsInDevelopmentEnabled (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaExtraDataVisitor - **DECLARES_PROPERTY** -> gui.battle_control.arena_visitor._ArenaExtraDataVisitor.queueType (Runtime property descriptor)
- gui.battle_control.arena_visitor._ArenaExtraDataVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaExtraDataVisitor.clear (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaExtraDataVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaExtraDataVisitor.isGfHudMechanicEnabled (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaExtraDataVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaExtraDataVisitor.getValue (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaExtraDataVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaExtraDataVisitor.isLowLevelBattle (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **INHERITS** -> skeletons.gui.battle_session.IClientArenaVisitor (Runtime class __bases__)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.hasDestructibleEntities (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_PROPERTY** -> gui.battle_control.arena_visitor._ClientArenaVisitor.extra (Runtime property descriptor)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.createByArena (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.hasDogTag (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaPositions (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.hasStepRepairPoints (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaPeriod (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.hasHealthBar (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.hasPlayerRanks (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.hasSectors (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_PROPERTY** -> gui.battle_control.arena_visitor._ClientArenaVisitor.gui (Runtime property descriptor)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaPeriodAdditionalInfo (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.isEnableExternalRespawn (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.getTeamSpawnPoints (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.getTeamSpawnPointsIterator (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaUniqueID (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.hasW2gtTag (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaBonusType (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.getRoundLength (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.createSkeleton (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_PROPERTY** -> gui.battle_control.arena_visitor._ClientArenaVisitor.type (Runtime property descriptor)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaGuiType (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaBonusCapsOverrides (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.hasCommendationsMessages (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.hasDynSquads (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaVehicles (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.getVehicleCircularAoiRadius (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaSubscription (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_PROPERTY** -> gui.battle_control.arena_visitor._ClientArenaVisitor.bonus (Runtime property descriptor)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.isArenaFogOfWarEnabled (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaExtraData (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.hasBattleNotifier (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.getVisibilityMinRadius (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.getComponentSystem (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.hasLiveTags (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.isArenaInWaiting (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_PROPERTY** -> gui.battle_control.arena_visitor._ClientArenaVisitor.modifiers (Runtime property descriptor)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaIcon (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaType (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.isSoloTeam (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaViewPoints (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaStatistics (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_PROPERTY** -> gui.battle_control.arena_visitor._ClientArenaVisitor.vehicles (Runtime property descriptor)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.getVisibilityMaxRadius (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.isBattleEndWarningEnabled (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaModifiers (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.hasGameEndMessage (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaPeriodEndTime (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.hasPlayerGroups (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.hasRespawns (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.hasPointsOfInterest (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.hasRage (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.clear (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.getArenaPeriodLength (Runtime class dictionary)
- gui.battle_control.arena_visitor._ClientArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ClientArenaVisitor.isArenaLeaveAllowed (Runtime class dictionary)
- gui.battle_control.arena_visitor.IArenaVisitor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_visitor.IArenaVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.IArenaVisitor.clear (Runtime class dictionary)
- gui.battle_control.arena_visitor - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.battle_control.arena_visitor._ArenaModifiersVisitor - **INHERITS** -> gui.battle_control.arena_visitor.IArenaVisitor (Runtime class __bases__)
- gui.battle_control.arena_visitor._ArenaModifiersVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaModifiersVisitor.getConstantsModification (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaModifiersVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaModifiersVisitor.clear (Runtime class dictionary)
- gui.battle_control.arena_visitor.catch_attribute_exception - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor - **INHERITS** -> gui.battle_control.arena_visitor.IArenaVisitor (Runtime class __bases__)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isMapbox (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isTrainingBattle (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isEpicRandomBattle (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isMapsTraining (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isWinback (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isStrongholdRange (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isEpicBattle (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.getLabel (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.hasLabel (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isInEpicRange (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isNonDesertionArena (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isBattleChatSupported (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor - **DECLARES_PROPERTY** -> gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.guiType (Runtime property descriptor)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isRandomBattle (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isRankedBattle (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isBattleRoyale (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.isEventBattle (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaGuiTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaGuiTypeVisitor.clear (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor - **INHERITS** -> gui.battle_control.arena_visitor.IArenaVisitor (Runtime class __bases__)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.canTakeSquadXP (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasBonusCap (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasAnyBonusCap (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.isDynSquadsSupported (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasBattleNotifier (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasStepRepairPoints (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.isSquadSupported (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasHealthBar (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasPlayerRanks (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasSectors (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasDestructibleEntities (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasDogTag (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasLiveTags (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasInBattleUpgrade (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.isFriendlyFireMode (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.clear (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasW2gtTag (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasPointsOfInterest (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasCommendationsMessages (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasGameEndMessage (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasCustomAllyDamageEffect (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasRage (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaBonusTypeVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaBonusTypeVisitor.hasSwitchSetups (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaVehiclesVisitor - **INHERITS** -> gui.battle_control.arena_visitor.IArenaVisitor (Runtime class __bases__)
- gui.battle_control.arena_visitor._ArenaVehiclesVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaVehiclesVisitor.getVehicleExtras (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaVehiclesVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaVehiclesVisitor.getVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_visitor._ArenaVehiclesVisitor - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._ArenaVehiclesVisitor.clear (Runtime class dictionary)
- gui.battle_control.arena_visitor - **IMPORTS** -> win_points (Runtime module namespace reference)
- gui.battle_control.arena_visitor - **IMPORTS** -> functools (Runtime module namespace reference)
- gui.battle_control.arena_visitor - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.battle_control.arena_visitor.BattleModifiers - **INHERITS** -> battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- gui.battle_control.arena_visitor.BattleModifiers - **INHERITS** -> battle_modifiers_common.battle_modifiers.BattleModifiers (Runtime class __bases__)
- gui.battle_control.arena_visitor.BattleModifiers - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.BattleModifiers.get (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.BattleModifiers.domain (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.BattleModifiers._initFromConfig (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.BattleModifiers.getConstantsModification (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.BattleModifiers.getVehicleModification (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.BattleModifiers.getVsePlansByAspect (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.BattleModifiers.retrieveDescr (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.BattleModifiers.id (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.BattleModifiers.haveScope (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.BattleModifiers._BattleModifiers__makeId (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.BattleModifiers.descr (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.BattleModifiers._initFromDescr (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.BattleModifiers.clearVehicleModifications (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.BattleModifiers.haveDomain (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.BattleModifiers.getConstantsOriginal (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.BattleModifiers.scope (Runtime class dictionary)
- gui.battle_control.arena_visitor.BattleModifiers - **DECLARES_METHOD** -> gui.battle_control.arena_visitor.BattleModifiers.clearConstantsModifications (Runtime class dictionary)
- gui.battle_control.arena_visitor._CAPS - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._CAPS.init (Runtime class dictionary)
- gui.battle_control.arena_visitor._CAPS - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._CAPS.checkAny (Runtime class dictionary)
- gui.battle_control.arena_visitor._CAPS - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._CAPS.get (Runtime class dictionary)
- gui.battle_control.arena_visitor._CAPS - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._CAPS.check (Runtime class dictionary)
- gui.battle_control.arena_visitor._CAPS - **DECLARES_METHOD** -> gui.battle_control.arena_visitor._CAPS.checkAll (Runtime class dictionary)