# AvatarInputHandler.MapCaseMode

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/AvatarInputHandler.MapCaseMode
- **Objects:** 322
- **Updated:** 2026-12-02 10:56:39

## Objects

### AvatarInputHandler.MapCaseMode

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/MapCaseMode.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 73, 
  "attribute_names": [
    "AIMING_MODE", 
    "AimingSystems", 
    "AracdeMinefieldControleMode", 
    "ArcadeCamera", 
    "ArcadeCameraState", 
    "ArcadeEquipmentConfigReader", 
    "ArcadeMapCaseControlMode", 
    "AreaOfEffectEquipment", 
    "ArtilleryEquipment", 
    "BattleReplay", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "CallbackDelayer", 
    "CombatSelectedArea", 
    "CommandMapping", 
    "EPIC_SOUND", 
    "EpicMapCaseControlMode", 
    "GUI", 
    "GUN_MARKER_TYPE", 
    "GunMarkerInfo", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "IControlMode", 
    "Keys", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "MAP_CASE_MODES", 
    "MapCaseControlMode", 
    "MapCaseControlModeBase", 
    "Math", 
    "NONE_INDEX", 
    "SERVER_TICK_LENGTH", 
    "SoundGroups", 
    "StrategicCamera", 
    "TRIGGER_TYPE", 
    "TriggersManager", 
    "Vector2", 
    "Vector3", 
    "_ArcadeBomberStrikeSelector", 
    "_ArcadeFLMinesSelector", 
    "_AreaStrikeSelector", 
    "_ArenaBoundArtilleryStrikeSelector", 
    "_ArenaBoundsAreaStrikeSelector", 
    "_ArtilleryStrikeSelector", 
    "_BomberStrikeSelector", 
    "_CannonStrikeSelector", 
    "_DEFAULT_STRIKE_DIRECTION", 
    "_DefaultStrikeSelector", 
    "_DirectionalAreaStrikeSelector", 
    "_FLMinesSensor", 
    "_ReconStrikeSelector", 
    "_STRIKE_SELECTORS", 
    "_SmokeStrikeSelector", 
    "_VehiclesSelector", 
    "_logger", 
    "absolute_import", 
    "activateMapCase", 
    "artefacts", 
    "dependency", 
    "gun_marker_ctrl", 
    "importClass", 
    "listvalues", 
    "logging", 
    "makeIntCompactDescrByID", 
    "turnOffMapCase", 
    "vehs_core", 
    "weakref"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.AIMING_MODE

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

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.AracdeMinefieldControleMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "MODE_NAME", 
    "_createCamera"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.AracdeMinefieldControleMode._createCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.AracdeMinefieldControleMode"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.ArcadeCameraState

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ArcadeCameraState(camDist, zoomSwitcherState)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "camDist", 
    "zoomSwitcherState"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.ArcadeCameraState._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.ArcadeCameraState"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.ArcadeCameraState._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ArcadeCameraState object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.ArcadeCameraState"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.ArcadeCameraState._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ArcadeCameraState object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.ArcadeCameraState"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.ArcadeCameraState.camDist

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.ArcadeCameraState"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.ArcadeCameraState.zoomSwitcherState

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.ArcadeCameraState"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.ArcadeEquipmentConfigReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_SHARED_ARCADE_SLOTS", 
    "initArcadeInformation", 
    "readArcadeInformation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Entities and Components, Events and Handlers

### AvatarInputHandler.MapCaseMode.ArcadeEquipmentConfigReader.initArcadeInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.ArcadeEquipmentConfigReader"
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Entities and Components, Events and Handlers

### AvatarInputHandler.MapCaseMode.ArcadeEquipmentConfigReader.readArcadeInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.ArcadeEquipmentConfigReader"
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Entities and Components, Events and Handlers

### AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "MODE_NAME", 
    "_createCamera", 
    "_getCameraDesiredShotPoint", 
    "_getPreferedPositionOnQuit", 
    "_initCamera"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
  ]
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode._createCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode._getCameraDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode._getPreferedPositionOnQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode._initCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "_readActionConfig", 
    "_readConfig", 
    "actionsConfig", 
    "applyRadiusVisible", 
    "areaAccurateCollision", 
    "areaColor", 
    "areaColorBlind", 
    "areaLength", 
    "areaRadius", 
    "areaShow", 
    "areaUsedPrefab", 
    "areaVisibleToEnemies", 
    "areaVisual", 
    "areaWidth", 
    "arenaAimLimits", 
    "attackerType", 
    "cameraPivotPosMax", 
    "cameraPivotPosMin", 
    "consumeAmmo", 
    "cooldownFactors", 
    "cooldownTime", 
    "delay", 
    "disableAllyDamage", 
    "duration", 
    "effects", 
    "explodeDestructible", 
    "lifetime", 
    "longDescription", 
    "longFilterAlert", 
    "markers", 
    "maxApplyRadius", 
    "minApplyRadius", 
    "noOwner", 
    "prepareTime", 
    "setUnavailableAfterAmmoLeft", 
    "sharedCooldownTime", 
    "shortDescription", 
    "shotEffect", 
    "shotSoundPreDelay", 
    "shotsNumber", 
    "tooltipIdentifiers", 
    "wwsoundEquipmentUsed", 
    "wwsoundShot"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.SharedCooldownConsumableConfigReader", 
    "items.artefacts.ArcadeEquipmentConfigReader", 
    "items.artefacts.EffectsConfigReader", 
    "items.artefacts.MarkersConfigReader"
  ]
}

**Additional Topics:** Equipment and Consumables, Visual Effects, Entities and Components, Events and Handlers

### AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment._readActionConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment"
}

**Additional Topics:** Equipment and Consumables, Visual Effects, Entities and Components, Events and Handlers

### AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment"
}

**Additional Topics:** Equipment and Consumables, Visual Effects, Entities and Components, Events and Handlers

### AvatarInputHandler.MapCaseMode.ArtilleryEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "launchVelocity"
  ], 
  "bases": [
    "BigWorld.UserDataObject"
  ]
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Entities and Components, Events and Handlers

### AvatarInputHandler.MapCaseMode.ArtilleryEquipment.launchVelocity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.ArtilleryEquipment"
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Entities and Components, Events and Handlers

### AvatarInputHandler.MapCaseMode.CTRL_MODE_NAME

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.CallbackDelayer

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

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Damage and Destruction, Entities and Components

### AvatarInputHandler.MapCaseMode.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.CombatSelectedArea

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "addLine", 
    "area", 
    "destroy", 
    "enableAccurateCollision", 
    "enableWaterCollision", 
    "pointInside", 
    "pointInsideCircle", 
    "position", 
    "relocate", 
    "setColor", 
    "setConstrainToArenaBounds", 
    "setGUIVisible", 
    "setMaxHeight", 
    "setNextPosition", 
    "setOverTerrainOffset", 
    "setSelectingDirection", 
    "setup", 
    "setupDefault", 
    "update", 
    "updateSize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.addLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, color, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.enableAccurateCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.enableWaterCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.pointInside

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.pointInsideCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, point, radius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.position

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.relocate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.setColor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.setConstrainToArenaBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.setGUIVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.setMaxHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.setNextPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nextPosition, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.setOverTerrainOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.setSelectingDirection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.setup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, direction, size, visualPath, color, marker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.setupDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, direction, size, marker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.updateSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.EPIC_SOUND

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "BF_EB_AIRSTRIKE_ATK", 
    "BF_EB_AIRSTRIKE_DEF", 
    "BF_EB_AIR_STRIKE_WARNING", 
    "BF_EB_AIR_SUPPORT", 
    "BF_EB_ALL_ENEMIES_DESTROYED", 
    "BF_EB_BASE_CAPTURE_SIREN_SOUND", 
    "BF_EB_CLOSED_ZONE_ARTILLERY", 
    "BF_EB_ENTER_CLOSED_ZONE", 
    "BF_EB_ENTER_PROTECTION_ZONE", 
    "BF_EB_EQUIPMENT_SOUND_LIST", 
    "BF_EB_GENERAL", 
    "BF_EB_GLOBAL_MESSAGE", 
    "BF_EB_HQ_DESTROYED_ATK_OR_DEF", 
    "BF_EB_LANDING_ZONE_PROTECTION", 
    "BF_EB_MAIN_OBJECTIVES_ALL_DOWN", 
    "BF_EB_MAIN_OBJECTIVES_ONE_DESTROYED", 
    "BF_EB_MAIN_OBJECTIVES_ONLY_ONE_LEFT", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_ATK", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_DEF", 
    "BF_EB_NEW_OBJECTIVE", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_ATK", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_DEF", 
    "BF_EB_RANK_UP", 
    "BF_EB_RECOVERY_CANCELED", 
    "BF_EB_RECOVERY_REQUESTED", 
    "BF_EB_RECOVERY_SUCCESSFUL", 
    "BF_EB_REINFORCEMENTS_ARRIVED", 
    "BF_EB_REINFORCEMENTS_CEASED", 
    "BF_EB_RETREAT_SUCCESSFUL", 
    "BF_EB_SPECIFIC_TIME", 
    "BF_EB_START_BATTLE", 
    "BF_EB_STOP_TICKING", 
    "BF_EB_TIME_OUT", 
    "BF_EB_VO_MESSAGES", 
    "BF_EB_WPN_ZONE_PROTECTION", 
    "BF_EB_ZONE_CAPTURED_ATK", 
    "BF_EB_ZONE_CAPTURED_DEF", 
    "BF_EB_ZONE_CONTESTED_ATK", 
    "BF_EB_ZONE_CONTESTED_DEF", 
    "EB_ABILITY_MINEFIELD_APPLY", 
    "EB_ABILITY_MINEFIELD_BLOCK", 
    "EB_ABILITY_MINEFIELD_HITS_TARGET", 
    "EB_ABILITY_RENOVATION_COMPLETED", 
    "EB_ABILITY_STEALTH_START", 
    "EB_ABILITY_STEALTH_STOP", 
    "EB_READY_FOR_DEPLOYMENT", 
    "EB_TANKS_UNLOCKED", 
    "EB_UI_ADD_TIME_EMERGENCE", 
    "EB_UI_CANNON_DESTRUCTION_CROSS", 
    "EB_UI_CANNON_DESTRUCTION_DISAPPEARANCE", 
    "EB_UI_CANNON_DESTRUCTION_EMERGENCE", 
    "EB_UI_REPPAIR_POINT_COMPLETED", 
    "EB_UI_REPPAIR_POINT_PROGRESS", 
    "EB_UI_REPPAIR_POINT_PROGRESS_STOP", 
    "EB_VO_RESERVE_UNLOCKED", 
    "EB_VO_RESERVE_UPGRADED", 
    "EB_VO_TANKS_UNLOCKED", 
    "EPIC_MSG_SOUNDS_ENABLED", 
    "EQUIPMENT_ACTIVATED", 
    "GAMEMODE_DEFAULT", 
    "GAMEMODE_GROUP", 
    "GAMEMODE_STATE", 
    "GUI_MAIN_AWARD", 
    "GUI_REWARD_SCREEN", 
    "HANGAR", 
    "PROGRESS_PAGE_ENTER", 
    "PROGRESS_PAGE_EXIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.EpicMapCaseControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "MODE_NAME"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode.MapCaseControlMode"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.GUN_MARKER_TYPE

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

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.GunMarkerInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

GunMarkerInfo(gunInstallationIndex, gunIndex, position, direction, size, dualAccSize, sizeOffset, collData)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "collData", 
    "direction", 
    "dualAccSize", 
    "gunIndex", 
    "gunInstallationIndex", 
    "position", 
    "size", 
    "sizeOffset"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.GunMarkerInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.GunMarkerInfo"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.GunMarkerInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GunMarkerInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.GunMarkerInfo"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.GunMarkerInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GunMarkerInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.GunMarkerInfo"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.GunMarkerInfo.collData

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.GunMarkerInfo"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.GunMarkerInfo.direction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.GunMarkerInfo"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.GunMarkerInfo.dualAccSize

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.GunMarkerInfo"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.GunMarkerInfo.gunIndex

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.GunMarkerInfo"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.GunMarkerInfo.gunInstallationIndex

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.GunMarkerInfo"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.GunMarkerInfo.position

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.GunMarkerInfo"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.GunMarkerInfo.size

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.GunMarkerInfo"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.GunMarkerInfo.sizeOffset

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.GunMarkerInfo"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getConfig", 
    "getFeaturesConfig", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache.getFeaturesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Controls and Input, Battle Logic, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.IControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "alwaysReceiveKeyEvents", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableSwitchAutorotationMode", 
    "getAimingMode", 
    "getDesiredShotPoint", 
    "getPreferredAutorotationMode", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isManualBind", 
    "isSelfVehicle", 
    "onAutorotationChanged", 
    "onMinimapClicked", 
    "onRecreateDevice", 
    "onSwitchViewpoint", 
    "prerequisites", 
    "resetAimingMode", 
    "resetGunMarkers", 
    "selectPlayer", 
    "selectViewPoint", 
    "setAimingMode", 
    "setForcedGuiControlMode", 
    "setGUIVisible", 
    "setGunMarkerFlag", 
    "setObservedVehicle", 
    "updateGunMarker", 
    "updateShootingStatus", 
    "updateTargetedEnemiesForGuns", 
    "updateTrajectory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.IControlMode.alwaysReceiveKeyEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.IControlMode.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.IControlMode.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IControlMode.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.IControlMode.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.IControlMode.enableSwitchAutorotationMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.IControlMode.getAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IControlMode.getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.IControlMode.getPreferredAutorotationMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.IControlMode.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.IControlMode.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.IControlMode.isManualBind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.IControlMode.isSelfVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.IControlMode.onAutorotationChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.IControlMode.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worldPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.MapCaseMode.IControlMode.onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.IControlMode.onSwitchViewpoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, cameraPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.MapCaseMode.IControlMode.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.IControlMode.resetAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IControlMode.resetGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IControlMode.selectPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.IControlMode.selectViewPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pointID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.MapCaseMode.IControlMode.setAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IControlMode.setForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.IControlMode.setGUIVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.IControlMode.setGunMarkerFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, positive, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IControlMode.setObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.IControlMode.updateGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.IControlMode.updateShootingStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, canShoot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.IControlMode.updateTargetedEnemiesForGuns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.IControlMode.updateTrajectory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.MapCaseControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "MODE_NAME", 
    "_createCamera", 
    "_getCameraDesiredShotPoint", 
    "_getPreferedPositionOnQuit", 
    "_initCamera"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.MapCaseControlMode._createCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlMode"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.MapCaseControlMode._getCameraDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlMode"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.MapCaseControlMode._getPreferedPositionOnQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.MapCaseControlMode._initCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlMode"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "MODE_NAME", 
    "_AIM_MODE", 
    "_DISTANCE", 
    "_MODE_NAME", 
    "_MapCaseControlModeBase__getDesiredShotPoint", 
    "_MapCaseControlModeBase__tick", 
    "_PREFERED_POSITION", 
    "_ZOOMSWICHER_STATE", 
    "_clearAimingLimits", 
    "_createCamera", 
    "_dynamicObjectsCache", 
    "_getCameraDesiredShotPoint", 
    "_getPreferedPositionOnQuit", 
    "_initCamera", 
    "_processSelection", 
    "_setAimingLimits", 
    "acceptsArcadeState", 
    "activateEquipment", 
    "aimingMode", 
    "camera", 
    "create", 
    "curVehicleID", 
    "deactivateCallback", 
    "destroy", 
    "disable", 
    "enable", 
    "equipmentID", 
    "getAimingMode", 
    "getDesiredShotPoint", 
    "guiSessionProvider", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isEnabled", 
    "isManualBind", 
    "onMinimapClicked", 
    "onRecreateDevice", 
    "prevCtlMode", 
    "setAimingMode", 
    "setGUIVisible", 
    "turnOff", 
    "updateGunMarker"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._MapCaseControlModeBase__getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._MapCaseControlModeBase__tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._clearAimingLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._createCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._getCameraDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._getPreferedPositionOnQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._initCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._processSelection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._setAimingLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.acceptsArcadeState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.activateEquipment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.aimingMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.camera

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.curVehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.equipmentID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.getAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.isManualBind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worldPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.setAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.setGUIVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.turnOff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.updateGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.NONE_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.SERVER_TICK_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode.TRIGGER_TYPE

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector2

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector2.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector2.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector2.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector2.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector2.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector2.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector2.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector2.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector2) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector2.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector2.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector2.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector2.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector2.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector2) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector2.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector2.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector2.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector2.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector2, arg0: Vector2) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector2.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector2.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector2.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector2.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector3

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ArcadeBomberStrikeSelector__intersected", 
    "_ArcadeBomberStrikeSelector__updateDirection", 
    "destroy", 
    "processHover", 
    "processSelection", 
    "tick"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector", 
    "AvatarInputHandler.MapCaseMode._VehiclesSelector"
  ]
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector._ArcadeBomberStrikeSelector__intersected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector._ArcadeBomberStrikeSelector__updateDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector.processHover

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector.processSelection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ArcadeFLMinesSelector__checkIntersectMines", 
    "_ArcadeFLMinesSelector__minesIntersected", 
    "destroy", 
    "processSelection", 
    "tick"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector", 
    "AvatarInputHandler.MapCaseMode._FLMinesSensor"
  ]
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector._ArcadeFLMinesSelector__checkIntersectMines

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector._ArcadeFLMinesSelector__minesIntersected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mines)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector.processSelection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._AreaStrikeSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_AreaStrikeSelector__areaUpdate", 
    "_enableWaterCollision", 
    "_getAreaSize", 
    "destroy", 
    "processHover", 
    "processReplayHover", 
    "processSelection", 
    "setGUIVisible", 
    "writeStateToReplay"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._DefaultStrikeSelector"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._AreaStrikeSelector._AreaStrikeSelector__areaUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._AreaStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._AreaStrikeSelector._enableWaterCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._AreaStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._AreaStrikeSelector._getAreaSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._AreaStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._AreaStrikeSelector.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._AreaStrikeSelector"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._AreaStrikeSelector.processHover

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._AreaStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._AreaStrikeSelector.processReplayHover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._AreaStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._AreaStrikeSelector.processSelection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._AreaStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._AreaStrikeSelector.setGUIVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._AreaStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._AreaStrikeSelector.writeStateToReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._AreaStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_ArenaBoundArtilleryStrikeSelector__intersected", 
    "_getRadius", 
    "destroy", 
    "tick"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector", 
    "AvatarInputHandler.MapCaseMode._VehiclesSelector"
  ]
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector._ArenaBoundArtilleryStrikeSelector__intersected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector._getRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Damage and Destruction, Entities and Components

### AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_enableAccurateCollision", 
    "_enableWaterCollision", 
    "_updateOutFromBoundsPosition", 
    "_updatePositionsAndVisibility", 
    "_validatePosition", 
    "destroy", 
    "processHover", 
    "processSelection", 
    "setGUIVisible"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._AreaStrikeSelector"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector._enableAccurateCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector._enableWaterCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector._updateOutFromBoundsPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector._updatePositionsAndVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector._validatePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector.processHover

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector.processSelection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector.setGUIVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ArtilleryStrikeSelector__intersected", 
    "_ArtilleryStrikeSelector__markerForceUpdate", 
    "_createMarker", 
    "destroy", 
    "onRecreateDevice", 
    "processHover", 
    "processReplayHover", 
    "processSelection", 
    "setGUIVisible", 
    "tick", 
    "writeStateToReplay"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._DefaultStrikeSelector", 
    "AvatarInputHandler.MapCaseMode._VehiclesSelector"
  ]
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector._ArtilleryStrikeSelector__intersected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector._ArtilleryStrikeSelector__markerForceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector._createMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, myArtyEquipment, areaRadius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector"
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Entities and Components, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.processHover

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.processReplayHover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.processSelection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.setGUIVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.writeStateToReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._BomberStrikeSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BomberStrikeSelector__intersected", 
    "destroy", 
    "tick"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector", 
    "AvatarInputHandler.MapCaseMode._VehiclesSelector"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._BomberStrikeSelector._BomberStrikeSelector__intersected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._BomberStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._BomberStrikeSelector.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._BomberStrikeSelector"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._BomberStrikeSelector.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._BomberStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._CannonStrikeSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_createMarker"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._CannonStrikeSelector._createMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, myArtyEquipment, areaRadius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._CannonStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.MapCaseMode._DefaultStrikeSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_DefaultStrikeSelector__tick", 
    "_TICK_DELAY", 
    "destroy", 
    "onRecreateDevice", 
    "processHover", 
    "processReplayHover", 
    "processSelection", 
    "setGUIVisible", 
    "tick"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._DefaultStrikeSelector._DefaultStrikeSelector__tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._DefaultStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._DefaultStrikeSelector"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._DefaultStrikeSelector"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.processHover

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._DefaultStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.processReplayHover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._DefaultStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.processSelection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._DefaultStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.setGUIVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._DefaultStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._DefaultStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "destroy", 
    "processHover", 
    "processSelection"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._AreaStrikeSelector"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector.processHover

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector.processSelection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._FLMinesSensor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_sessionProvider", 
    "destroy", 
    "isIntersectMine"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._FLMinesSensor.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._FLMinesSensor"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._FLMinesSensor.isIntersectMine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._FLMinesSensor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._ReconStrikeSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ReconStrikeSelector__intersected", 
    "destroy", 
    "tick"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._AreaStrikeSelector", 
    "AvatarInputHandler.MapCaseMode._VehiclesSelector"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._ReconStrikeSelector._ReconStrikeSelector__intersected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ReconStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._ReconStrikeSelector.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ReconStrikeSelector"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._ReconStrikeSelector.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._ReconStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._SmokeStrikeSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SmokeStrikeSelector__intersected", 
    "destroy", 
    "tick"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector", 
    "AvatarInputHandler.MapCaseMode._VehiclesSelector"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._SmokeStrikeSelector._SmokeStrikeSelector__intersected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._SmokeStrikeSelector"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._SmokeStrikeSelector.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._SmokeStrikeSelector"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, Equipment and Consumables

### AvatarInputHandler.MapCaseMode._SmokeStrikeSelector.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._SmokeStrikeSelector"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._VehiclesSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_VehiclesSelector__clearEdgedVehicles", 
    "_VehiclesSelector__onVehicleLeaveWorld", 
    "_validateVehicle", 
    "destroy", 
    "highlightVehicles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._VehiclesSelector._VehiclesSelector__clearEdgedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._VehiclesSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._VehiclesSelector._VehiclesSelector__onVehicleLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._VehiclesSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._VehiclesSelector._validateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._VehiclesSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._VehiclesSelector.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._VehiclesSelector"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.MapCaseMode._VehiclesSelector.highlightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.MapCaseMode._VehiclesSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode._logger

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.activateMapCase

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (equipmentID, deactivateCallback, controlMode)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.importClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (classPath, defaultMod)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.makeIntCompactDescrByID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeName, nationID, itemID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.MapCaseMode.turnOffMapCase

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (equipmentID, controlMode)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

## Relationships

- AvatarInputHandler.MapCaseMode - **IMPORTS** -> AvatarInputHandler.DynamicCameras.StrategicCamera (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode.TRIGGER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.ArcadeEquipmentConfigReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.ArcadeEquipmentConfigReader - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.ArcadeEquipmentConfigReader.readArcadeInformation (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.ArcadeEquipmentConfigReader - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.ArcadeEquipmentConfigReader.initArcadeInformation (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.getPreferredAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.isManualBind (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.updateTargetedEnemiesForGuns (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.isSelfVehicle (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.onSwitchViewpoint (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.setAimingMode (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.getAimingMode (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.create (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.selectPlayer (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.updateTrajectory (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.resetGunMarkers (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.updateShootingStatus (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.selectViewPoint (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.setGunMarkerFlag (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.prerequisites (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.resetAimingMode (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.onMinimapClicked (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.enableSwitchAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.onAutorotationChanged (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.setObservedVehicle (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IControlMode.updateGunMarker (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode - **IMPORTS** -> GUI (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector3.set (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector3.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector3.distTo (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.Vector3.pitch (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector3.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector3.cross2D (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector3.scale (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector3.angle (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector3.setVector (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.Vector3.yaw (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector3.getVector (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector3.isZero (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.Vector3.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector3.tuple (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector3.normalise (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector3.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.Vector3.isReference (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.Vector3.z (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector3.list (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector3.signedAngle (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector3.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.Vector3.length (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.Vector3.y (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.Vector3.x (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector3.dot (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._CannonStrikeSelector - **INHERITS** -> AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._CannonStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._CannonStrikeSelector._createMarker (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector - **INHERITS** -> AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector - **INHERITS** -> AvatarInputHandler.MapCaseMode._VehiclesSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector._getRadius (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector._ArenaBoundArtilleryStrikeSelector__intersected (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector.tick (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.AracdeMinefieldControleMode - **INHERITS** -> AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.AracdeMinefieldControleMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.AracdeMinefieldControleMode._createCamera (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._VehiclesSelector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._VehiclesSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._VehiclesSelector._VehiclesSelector__clearEdgedVehicles (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._VehiclesSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._VehiclesSelector.highlightVehicles (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._VehiclesSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._VehiclesSelector.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._VehiclesSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._VehiclesSelector._validateVehicle (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._VehiclesSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._VehiclesSelector._VehiclesSelector__onVehicleLeaveWorld (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **INHERITS** -> AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.isManualBind (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.acceptsArcadeState (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.create (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._MapCaseControlModeBase__tick (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.setAimingMode (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.getAimingMode (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.turnOff (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.isEnabled (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.equipmentID (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.camera (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._MapCaseControlModeBase__getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._createCamera (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._clearAimingLimits (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._getCameraDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._initCamera (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.enable (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.activateEquipment (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._getPreferedPositionOnQuit (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._processSelection (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._setAimingLimits (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.onMinimapClicked (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.disable (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.aimingMode (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.curVehicleID (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.updateGunMarker (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._DefaultStrikeSelector - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._DefaultStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._DefaultStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._DefaultStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.processHover (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._DefaultStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.processReplayHover (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._DefaultStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._DefaultStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.tick (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._DefaultStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._DefaultStrikeSelector._DefaultStrikeSelector__tick (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._DefaultStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.processSelection (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode - **IMPORTS** -> AvatarInputHandler.DynamicCameras.ArcadeCamera (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode.MapCaseControlMode - **INHERITS** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.MapCaseControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlMode._createCamera (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlMode._getPreferedPositionOnQuit (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlMode._getCameraDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.MapCaseControlMode._initCamera (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._FLMinesSensor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._FLMinesSensor - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._FLMinesSensor.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._FLMinesSensor - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._FLMinesSensor.isIntersectMine (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector - **INHERITS** -> AvatarInputHandler.MapCaseMode._AreaStrikeSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector.processHover (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector.processSelection (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode - **IMPORTS** -> Keys (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode.EPIC_SOUND - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector - **INHERITS** -> AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector - **INHERITS** -> AvatarInputHandler.MapCaseMode._VehiclesSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector._ArcadeBomberStrikeSelector__intersected (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector.processHover (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector._ArcadeBomberStrikeSelector__updateDirection (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector.tick (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector.processSelection (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.ArtilleryEquipment - **INHERITS** -> BigWorld.UserDataObject (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.ArtilleryEquipment - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.ArtilleryEquipment.launchVelocity (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector - **INHERITS** -> AvatarInputHandler.MapCaseMode._AreaStrikeSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector._enableAccurateCollision (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector._updatePositionsAndVisibility (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector.processHover (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector._enableWaterCollision (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector._updateOutFromBoundsPosition (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector._validatePosition (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector.processSelection (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode - **IMPORTS** -> Math (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode.GunMarkerInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.GunMarkerInfo - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.GunMarkerInfo.sizeOffset (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.GunMarkerInfo - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.GunMarkerInfo._make (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.GunMarkerInfo - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.GunMarkerInfo.direction (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.GunMarkerInfo - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.GunMarkerInfo._replace (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.GunMarkerInfo - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.GunMarkerInfo._asdict (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.GunMarkerInfo - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.GunMarkerInfo.size (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.GunMarkerInfo - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.GunMarkerInfo.gunInstallationIndex (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.GunMarkerInfo - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.GunMarkerInfo.dualAccSize (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.GunMarkerInfo - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.GunMarkerInfo.collData (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.GunMarkerInfo - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.GunMarkerInfo.gunIndex (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.GunMarkerInfo - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.GunMarkerInfo.position (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment - **INHERITS** -> items.artefacts.TooltipConfigReader (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment - **INHERITS** -> items.artefacts.SharedCooldownConsumableConfigReader (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment - **INHERITS** -> items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment - **INHERITS** -> items.artefacts.EffectsConfigReader (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment - **INHERITS** -> items.artefacts.MarkersConfigReader (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment._readActionConfig (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment._readConfig (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector - **INHERITS** -> AvatarInputHandler.MapCaseMode._DefaultStrikeSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector - **INHERITS** -> AvatarInputHandler.MapCaseMode._VehiclesSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector._createMarker (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.writeStateToReplay (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector._ArtilleryStrikeSelector__markerForceUpdate (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.processReplayHover (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.processHover (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector._ArtilleryStrikeSelector__intersected (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.tick (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.processSelection (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode - **IMPORTS** -> AvatarInputHandler.AimingSystems (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode - **IMPORTS** -> AvatarInputHandler.gun_marker_ctrl (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode.ArcadeCameraState - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.ArcadeCameraState - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.ArcadeCameraState._make (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.ArcadeCameraState - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.ArcadeCameraState.camDist (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.ArcadeCameraState - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.ArcadeCameraState._replace (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.ArcadeCameraState - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.ArcadeCameraState._asdict (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.ArcadeCameraState - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.ArcadeCameraState.zoomSwitcherState (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.CombatSelectedArea.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.CombatSelectedArea.setMaxHeight (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.CombatSelectedArea.update (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.CombatSelectedArea.enableWaterCollision (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.CombatSelectedArea.setConstrainToArenaBounds (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.CombatSelectedArea.setupDefault (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.CombatSelectedArea.position (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.CombatSelectedArea.relocate (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.CombatSelectedArea.updateSize (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.CombatSelectedArea.setColor (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.CombatSelectedArea.area (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.CombatSelectedArea.setup (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.CombatSelectedArea.setNextPosition (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.CombatSelectedArea.addLine (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.CombatSelectedArea.setSelectingDirection (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.CombatSelectedArea.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.CombatSelectedArea.enableAccurateCollision (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.CombatSelectedArea.setOverTerrainOffset (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.CombatSelectedArea.pointInside (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.CombatSelectedArea.pointInsideCircle (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.EpicMapCaseControlMode - **INHERITS** -> AvatarInputHandler.MapCaseMode.MapCaseControlMode (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode._SmokeStrikeSelector - **INHERITS** -> AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._SmokeStrikeSelector - **INHERITS** -> AvatarInputHandler.MapCaseMode._VehiclesSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._SmokeStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._SmokeStrikeSelector._SmokeStrikeSelector__intersected (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._SmokeStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._SmokeStrikeSelector.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._SmokeStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._SmokeStrikeSelector.tick (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.CallbackDelayer.delayCallback (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.CallbackDelayer.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.CallbackDelayer.stopCallback (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler.MapCaseMode._BomberStrikeSelector - **INHERITS** -> AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._BomberStrikeSelector - **INHERITS** -> AvatarInputHandler.MapCaseMode._VehiclesSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._BomberStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._BomberStrikeSelector._BomberStrikeSelector__intersected (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._BomberStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._BomberStrikeSelector.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._BomberStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._BomberStrikeSelector.tick (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode - **INHERITS** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode._createCamera (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode._getPreferedPositionOnQuit (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode._getCameraDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode._initCamera (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._AreaStrikeSelector - **INHERITS** -> AvatarInputHandler.MapCaseMode._DefaultStrikeSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._AreaStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._AreaStrikeSelector.writeStateToReplay (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._AreaStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._AreaStrikeSelector.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._AreaStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._AreaStrikeSelector._AreaStrikeSelector__areaUpdate (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._AreaStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._AreaStrikeSelector.processHover (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._AreaStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._AreaStrikeSelector._enableWaterCollision (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._AreaStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._AreaStrikeSelector._getAreaSize (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._AreaStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._AreaStrikeSelector.processReplayHover (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._AreaStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._AreaStrikeSelector.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._AreaStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._AreaStrikeSelector.processSelection (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode - **IMPORTS** -> logging (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector - **INHERITS** -> AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector - **INHERITS** -> AvatarInputHandler.MapCaseMode._FLMinesSensor (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector._ArcadeFLMinesSelector__checkIntersectMines (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector._ArcadeFLMinesSelector__minesIntersected (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector.tick (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector.processSelection (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.GUN_MARKER_TYPE - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode - **IMPORTS** -> weakref (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode - **IMPORTS** -> TriggersManager (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode.Vector2 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector2.set (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector2.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.Vector2.y (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector2.tuple (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.Vector2.length (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector2.normalise (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.Vector2.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector2.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector2.distTo (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.Vector2.x (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector2.angle (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.MapCaseMode.Vector2.isReference (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector2.cross2D (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector2.getVector (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector2.scale (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector2.setVector (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector2.list (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector2.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector2.signedAngle (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector2.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode.Vector2.dot (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode - **IMPORTS** -> items.artefacts (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode._ReconStrikeSelector - **INHERITS** -> AvatarInputHandler.MapCaseMode._AreaStrikeSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._ReconStrikeSelector - **INHERITS** -> AvatarInputHandler.MapCaseMode._VehiclesSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._ReconStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ReconStrikeSelector._ReconStrikeSelector__intersected (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ReconStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ReconStrikeSelector.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ReconStrikeSelector - **DECLARES_METHOD** -> AvatarInputHandler.MapCaseMode._ReconStrikeSelector.tick (Runtime class dictionary)