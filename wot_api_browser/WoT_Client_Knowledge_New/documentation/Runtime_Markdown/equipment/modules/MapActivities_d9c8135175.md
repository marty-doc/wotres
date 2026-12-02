# MapActivities

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/MapActivities
- **Objects:** 118
- **Updated:** 2026-12-02 10:56:59

## Objects

### MapActivities

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/MapActivities.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BaseMapActivity", 
    "BigWorld", 
    "ExplosionActivity", 
    "IMapActivities", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "MapActivities", 
    "PixieBG", 
    "PlayerEvents", 
    "ResMgr", 
    "ScenarioActivity", 
    "SoundGroups", 
    "Timer", 
    "WarplaneActivity", 
    "WaveImpulse", 
    "_createActivity", 
    "absolute_import", 
    "dependency", 
    "division", 
    "makeCallbackWeak", 
    "math", 
    "random", 
    "startActivity", 
    "sys"
  ]
}

### MapActivities.ARENA_PERIOD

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

**Additional Topics:** Battle Logic

### MapActivities.BaseMapActivity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_readInterval", 
    "_readName", 
    "arenaPeriod", 
    "canPauseVisuals", 
    "canResumeVisuals", 
    "canStart", 
    "create", 
    "destroy", 
    "isActive", 
    "isOver", 
    "isPaused", 
    "isRepeating", 
    "isVisualsPaused", 
    "name", 
    "pauseVisuals", 
    "resumeVisuals", 
    "setStartTime", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### MapActivities.BaseMapActivity._readInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity._readName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.arenaPeriod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MapActivities.BaseMapActivity"
}

**Additional Topics:** Battle Logic

### MapActivities.BaseMapActivity.canPauseVisuals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.canResumeVisuals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.canStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.BaseMapActivity"
}

**Additional Topics:** Damage and Destruction

### MapActivities.BaseMapActivity.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.isOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.isRepeating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.isVisualsPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.pauseVisuals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.resumeVisuals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.setStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.ExplosionActivity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ExplosionActivity__endEventCallback", 
    "_ExplosionActivity__onModelLoaded", 
    "_ExplosionActivity__playSound", 
    "_ExplosionActivity__update", 
    "_ExplosionActivity__waitEnterWorld", 
    "canStart", 
    "clampStartTime", 
    "create", 
    "isActive", 
    "isOver", 
    "pause", 
    "setPeriod", 
    "setStartTime", 
    "start", 
    "stop"
  ], 
  "bases": [
    "MapActivities.BaseMapActivity"
  ]
}

**Additional Topics:** Visual Effects

### MapActivities.ExplosionActivity._ExplosionActivity__endEventCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.ExplosionActivity"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Visual Effects

### MapActivities.ExplosionActivity._ExplosionActivity__onModelLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.ExplosionActivity"
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects

### MapActivities.ExplosionActivity._ExplosionActivity__playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.ExplosionActivity"
}

**Additional Topics:** Sound and Audio, Visual Effects

### MapActivities.ExplosionActivity._ExplosionActivity__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.ExplosionActivity"
}

**Additional Topics:** Visual Effects

### MapActivities.ExplosionActivity._ExplosionActivity__waitEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.ExplosionActivity"
}

**Additional Topics:** Visual Effects

### MapActivities.ExplosionActivity.canStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.ExplosionActivity"
}

**Additional Topics:** Visual Effects

### MapActivities.ExplosionActivity.clampStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.ExplosionActivity"
}

**Additional Topics:** Visual Effects

### MapActivities.ExplosionActivity.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.ExplosionActivity"
}

**Additional Topics:** Visual Effects

### MapActivities.ExplosionActivity.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.ExplosionActivity"
}

**Additional Topics:** Visual Effects

### MapActivities.ExplosionActivity.isOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.ExplosionActivity"
}

**Additional Topics:** Visual Effects

### MapActivities.ExplosionActivity.pause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.ExplosionActivity"
}

**Additional Topics:** Visual Effects

### MapActivities.ExplosionActivity.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interval)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.ExplosionActivity"
}

**Additional Topics:** Visual Effects

### MapActivities.ExplosionActivity.setStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.ExplosionActivity"
}

**Additional Topics:** Visual Effects

### MapActivities.ExplosionActivity.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.ExplosionActivity"
}

**Additional Topics:** Visual Effects

### MapActivities.ExplosionActivity.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.ExplosionActivity"
}

**Additional Topics:** Visual Effects

### MapActivities.IMapActivities

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "generateOfflineActivities", 
    "setPauseVisuals", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### MapActivities.IMapActivities.generateOfflineActivities

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.IMapActivities"
}

### MapActivities.IMapActivities.setPauseVisuals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPause)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.IMapActivities"
}

### MapActivities.IMapActivities.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, targetTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.IMapActivities"
}

### MapActivities.IMapActivities.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.IMapActivities"
}

### MapActivities.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### MapActivities.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### MapActivities.MapActivities

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_MapActivities__generateActivities", 
    "_MapActivities__onArenaPeriodChange", 
    "_MapActivities__onAvatarBecomeNonPlayer", 
    "_MapActivities__onAvatarBecomePlayer", 
    "_MapActivities__onAvatarReady", 
    "_MapActivities__onPeriodicTimer", 
    "_MapActivities__setStartTimes", 
    "_MapActivities__startArenaPeriodSpecificActivities", 
    "_generateArenaActivities", 
    "_pauseActivitiesVisuals", 
    "_pauseActivityVisuals", 
    "_resumeActivitiesVisuals", 
    "_resumeActivityVisuals", 
    "destroy", 
    "generateArenaActivitiesTests", 
    "generateOfflineActivities", 
    "setPauseVisuals", 
    "start", 
    "stop"
  ], 
  "bases": [
    "skeletons.map_activities.IMapActivities"
  ]
}

### MapActivities.MapActivities._MapActivities__generateActivities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.MapActivities._MapActivities__onArenaPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, periodEndTime, periodLength, periodAdditionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.MapActivities"
}

**Additional Topics:** Battle Logic

### MapActivities.MapActivities._MapActivities__onAvatarBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.MapActivities"
}

**Additional Topics:** Entities and Components

### MapActivities.MapActivities._MapActivities__onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.MapActivities"
}

**Additional Topics:** Entities and Components

### MapActivities.MapActivities._MapActivities__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.MapActivities"
}

**Additional Topics:** Entities and Components

### MapActivities.MapActivities._MapActivities__onPeriodicTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.MapActivities"
}

**Additional Topics:** Timers and Scheduling

### MapActivities.MapActivities._MapActivities__setStartTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startTimes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.MapActivities._MapActivities__startArenaPeriodSpecificActivities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, periodStartTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.MapActivities"
}

**Additional Topics:** Battle Logic

### MapActivities.MapActivities._generateArenaActivities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.MapActivities"
}

**Additional Topics:** Battle Logic

### MapActivities.MapActivities._pauseActivitiesVisuals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.MapActivities._pauseActivityVisuals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (activity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.MapActivities._resumeActivitiesVisuals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.MapActivities._resumeActivityVisuals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (activity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.MapActivities.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.MapActivities"
}

**Additional Topics:** Damage and Destruction

### MapActivities.MapActivities.generateArenaActivitiesTests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.MapActivities"
}

**Additional Topics:** Battle Logic

### MapActivities.MapActivities.generateOfflineActivities

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.MapActivities.setPauseVisuals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPause)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.MapActivities.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, targetTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.MapActivities.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.PixieBG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_PixieBG__callback", 
    "_PixieBG__data", 
    "_PixieBG__loader", 
    "clear", 
    "destroy", 
    "enablePixie", 
    "force", 
    "name", 
    "onLoad", 
    "onPixieLoaded", 
    "pixie", 
    "scale", 
    "stopEmission", 
    "stopLoading"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### MapActivities.PixieBG.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.PixieBG"
}

### MapActivities.PixieBG.destroy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.PixieBG"
}

**Additional Topics:** Damage and Destruction

### MapActivities.PixieBG.enablePixie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (pixie, turnOn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.PixieBG"
}

### MapActivities.PixieBG.force

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, force)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.PixieBG"
}

### MapActivities.PixieBG.onLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (pixieBGRef, newPixie)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.PixieBG"
}

### MapActivities.PixieBG.onPixieLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newPixie)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.PixieBG"
}

### MapActivities.PixieBG.scale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.PixieBG"
}

### MapActivities.PixieBG.stopEmission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.PixieBG"
}

**Additional Topics:** Missions and Objectives

### MapActivities.PixieBG.stopLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.PixieBG"
}

### MapActivities.ScenarioActivity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ScenarioActivity__onPeriodicTimer", 
    "canStart", 
    "create", 
    "isActive", 
    "isOver", 
    "isVisualsPaused", 
    "pauseVisuals", 
    "resumeVisuals", 
    "setStartTime", 
    "start", 
    "stop"
  ], 
  "bases": [
    "MapActivities.BaseMapActivity"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### MapActivities.ScenarioActivity._ScenarioActivity__onPeriodicTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.ScenarioActivity"
}

**Additional Topics:** Timers and Scheduling, Battle Modes and Scenarios

### MapActivities.ScenarioActivity.canStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.ScenarioActivity"
}

**Additional Topics:** Battle Modes and Scenarios

### MapActivities.ScenarioActivity.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.ScenarioActivity"
}

**Additional Topics:** Battle Modes and Scenarios

### MapActivities.ScenarioActivity.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.ScenarioActivity"
}

**Additional Topics:** Battle Modes and Scenarios

### MapActivities.ScenarioActivity.isOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.ScenarioActivity"
}

**Additional Topics:** Battle Modes and Scenarios

### MapActivities.ScenarioActivity.isVisualsPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.ScenarioActivity"
}

**Additional Topics:** Battle Modes and Scenarios

### MapActivities.ScenarioActivity.pauseVisuals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.ScenarioActivity"
}

**Additional Topics:** Battle Modes and Scenarios

### MapActivities.ScenarioActivity.resumeVisuals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.ScenarioActivity"
}

**Additional Topics:** Battle Modes and Scenarios

### MapActivities.ScenarioActivity.setStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.ScenarioActivity"
}

**Additional Topics:** Battle Modes and Scenarios

### MapActivities.ScenarioActivity.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.ScenarioActivity"
}

**Additional Topics:** Battle Modes and Scenarios

### MapActivities.ScenarioActivity.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.ScenarioActivity"
}

**Additional Topics:** Battle Modes and Scenarios

### MapActivities.Timer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_Timer__timeMethod", 
    "getTime", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Timers and Scheduling

### MapActivities.Timer._Timer__timeMethod

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

time() -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.Timer"
}

**Additional Topics:** Timers and Scheduling

### MapActivities.Timer.getTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.Timer"
}

**Additional Topics:** Timers and Scheduling

### MapActivities.Timer.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.Timer"
}

**Additional Topics:** Timers and Scheduling

### MapActivities.WarplaneActivity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "FADE_TIME", 
    "_WarplaneActivity__loadEffects", 
    "_WarplaneActivity__onModelLoaded", 
    "_WarplaneActivity__onParticlesLoaded", 
    "_WarplaneActivity__update", 
    "_WarplaneActivity__waitEnterWorld", 
    "canStart", 
    "clampStartTime", 
    "create", 
    "isActive", 
    "isOver", 
    "isPaused", 
    "isVisualsPaused", 
    "pause", 
    "pauseVisuals", 
    "resumeVisuals", 
    "setPeriod", 
    "setStartTime", 
    "start", 
    "stop"
  ], 
  "bases": [
    "MapActivities.BaseMapActivity"
  ]
}

### MapActivities.WarplaneActivity._WarplaneActivity__loadEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.WarplaneActivity"
}

**Additional Topics:** Visual Effects

### MapActivities.WarplaneActivity._WarplaneActivity__onModelLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.WarplaneActivity"
}

**Additional Topics:** Battle Modes and Scenarios

### MapActivities.WarplaneActivity._WarplaneActivity__onParticlesLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pixieBG)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.WarplaneActivity"
}

**Additional Topics:** Visual Effects

### MapActivities.WarplaneActivity._WarplaneActivity__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity._WarplaneActivity__waitEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.canStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.clampStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.isOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.isVisualsPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.pause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.pauseVisuals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.resumeVisuals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.setStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WaveImpulse

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_WaveImpulse__loop", 
    "destroy", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### MapActivities.WaveImpulse._WaveImpulse__loop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.WaveImpulse"
}

### MapActivities.WaveImpulse.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.WaveImpulse"
}

**Additional Topics:** Damage and Destruction

### MapActivities.WaveImpulse.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapActivities.WaveImpulse"
}

### MapActivities._createActivity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typeName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### MapActivities.makeCallbackWeak

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### MapActivities.startActivity

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- MapActivities.WarplaneActivity - **INHERITS** -> MapActivities.BaseMapActivity (Runtime class __bases__)
- MapActivities.WarplaneActivity - **DECLARES_METHOD** -> MapActivities.WarplaneActivity.isOver (Runtime class dictionary)
- MapActivities.WarplaneActivity - **DECLARES_METHOD** -> MapActivities.WarplaneActivity.resumeVisuals (Runtime class dictionary)
- MapActivities.WarplaneActivity - **DECLARES_METHOD** -> MapActivities.WarplaneActivity.isVisualsPaused (Runtime class dictionary)
- MapActivities.WarplaneActivity - **DECLARES_METHOD** -> MapActivities.WarplaneActivity._WarplaneActivity__update (Runtime class dictionary)
- MapActivities.WarplaneActivity - **DECLARES_METHOD** -> MapActivities.WarplaneActivity.stop (Runtime class dictionary)
- MapActivities.WarplaneActivity - **DECLARES_METHOD** -> MapActivities.WarplaneActivity._WarplaneActivity__loadEffects (Runtime class dictionary)
- MapActivities.WarplaneActivity - **DECLARES_METHOD** -> MapActivities.WarplaneActivity.canStart (Runtime class dictionary)
- MapActivities.WarplaneActivity - **DECLARES_METHOD** -> MapActivities.WarplaneActivity._WarplaneActivity__onModelLoaded (Runtime class dictionary)
- MapActivities.WarplaneActivity - **DECLARES_METHOD** -> MapActivities.WarplaneActivity.isActive (Runtime class dictionary)
- MapActivities.WarplaneActivity - **DECLARES_METHOD** -> MapActivities.WarplaneActivity.pauseVisuals (Runtime class dictionary)
- MapActivities.WarplaneActivity - **DECLARES_METHOD** -> MapActivities.WarplaneActivity.setPeriod (Runtime class dictionary)
- MapActivities.WarplaneActivity - **DECLARES_METHOD** -> MapActivities.WarplaneActivity.pause (Runtime class dictionary)
- MapActivities.WarplaneActivity - **DECLARES_METHOD** -> MapActivities.WarplaneActivity._WarplaneActivity__onParticlesLoaded (Runtime class dictionary)
- MapActivities.WarplaneActivity - **DECLARES_METHOD** -> MapActivities.WarplaneActivity.create (Runtime class dictionary)
- MapActivities.WarplaneActivity - **DECLARES_METHOD** -> MapActivities.WarplaneActivity.start (Runtime class dictionary)
- MapActivities.WarplaneActivity - **DECLARES_METHOD** -> MapActivities.WarplaneActivity.clampStartTime (Runtime class dictionary)
- MapActivities.WarplaneActivity - **DECLARES_METHOD** -> MapActivities.WarplaneActivity.setStartTime (Runtime class dictionary)
- MapActivities.WarplaneActivity - **DECLARES_METHOD** -> MapActivities.WarplaneActivity.isPaused (Runtime class dictionary)
- MapActivities.WarplaneActivity - **DECLARES_METHOD** -> MapActivities.WarplaneActivity._WarplaneActivity__waitEnterWorld (Runtime class dictionary)
- MapActivities.ScenarioActivity - **INHERITS** -> MapActivities.BaseMapActivity (Runtime class __bases__)
- MapActivities.ScenarioActivity - **DECLARES_METHOD** -> MapActivities.ScenarioActivity.isOver (Runtime class dictionary)
- MapActivities.ScenarioActivity - **DECLARES_METHOD** -> MapActivities.ScenarioActivity.pauseVisuals (Runtime class dictionary)
- MapActivities.ScenarioActivity - **DECLARES_METHOD** -> MapActivities.ScenarioActivity.isVisualsPaused (Runtime class dictionary)
- MapActivities.ScenarioActivity - **DECLARES_METHOD** -> MapActivities.ScenarioActivity.resumeVisuals (Runtime class dictionary)
- MapActivities.ScenarioActivity - **DECLARES_METHOD** -> MapActivities.ScenarioActivity.create (Runtime class dictionary)
- MapActivities.ScenarioActivity - **DECLARES_METHOD** -> MapActivities.ScenarioActivity.stop (Runtime class dictionary)
- MapActivities.ScenarioActivity - **DECLARES_METHOD** -> MapActivities.ScenarioActivity.start (Runtime class dictionary)
- MapActivities.ScenarioActivity - **DECLARES_METHOD** -> MapActivities.ScenarioActivity.setStartTime (Runtime class dictionary)
- MapActivities.ScenarioActivity - **DECLARES_METHOD** -> MapActivities.ScenarioActivity.isActive (Runtime class dictionary)
- MapActivities.ScenarioActivity - **DECLARES_METHOD** -> MapActivities.ScenarioActivity.canStart (Runtime class dictionary)
- MapActivities.ScenarioActivity - **DECLARES_METHOD** -> MapActivities.ScenarioActivity._ScenarioActivity__onPeriodicTimer (Runtime class dictionary)
- MapActivities.Timer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- MapActivities.Timer - **DECLARES_METHOD** -> MapActivities.Timer._Timer__timeMethod (Runtime class dictionary)
- MapActivities.Timer - **DECLARES_METHOD** -> MapActivities.Timer.getTime (Runtime class dictionary)
- MapActivities.Timer - **DECLARES_METHOD** -> MapActivities.Timer.init (Runtime class dictionary)
- MapActivities - **IMPORTS** -> PlayerEvents (Runtime module namespace reference)
- MapActivities.WaveImpulse - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- MapActivities.WaveImpulse - **DECLARES_METHOD** -> MapActivities.WaveImpulse.start (Runtime class dictionary)
- MapActivities.WaveImpulse - **DECLARES_METHOD** -> MapActivities.WaveImpulse.destroy (Runtime class dictionary)
- MapActivities.WaveImpulse - **DECLARES_METHOD** -> MapActivities.WaveImpulse._WaveImpulse__loop (Runtime class dictionary)
- MapActivities.MapActivities - **INHERITS** -> skeletons.map_activities.IMapActivities (Runtime class __bases__)
- MapActivities.MapActivities - **DECLARES_METHOD** -> MapActivities.MapActivities._resumeActivitiesVisuals (Runtime class dictionary)
- MapActivities.MapActivities - **DECLARES_METHOD** -> MapActivities.MapActivities._resumeActivityVisuals (Runtime class dictionary)
- MapActivities.MapActivities - **DECLARES_METHOD** -> MapActivities.MapActivities._MapActivities__onArenaPeriodChange (Runtime class dictionary)
- MapActivities.MapActivities - **DECLARES_METHOD** -> MapActivities.MapActivities._generateArenaActivities (Runtime class dictionary)
- MapActivities.MapActivities - **DECLARES_METHOD** -> MapActivities.MapActivities.stop (Runtime class dictionary)
- MapActivities.MapActivities - **DECLARES_METHOD** -> MapActivities.MapActivities.setPauseVisuals (Runtime class dictionary)
- MapActivities.MapActivities - **DECLARES_METHOD** -> MapActivities.MapActivities._MapActivities__onAvatarBecomePlayer (Runtime class dictionary)
- MapActivities.MapActivities - **DECLARES_METHOD** -> MapActivities.MapActivities._MapActivities__onAvatarReady (Runtime class dictionary)
- MapActivities.MapActivities - **DECLARES_METHOD** -> MapActivities.MapActivities.generateOfflineActivities (Runtime class dictionary)
- MapActivities.MapActivities - **DECLARES_METHOD** -> MapActivities.MapActivities._pauseActivitiesVisuals (Runtime class dictionary)
- MapActivities.MapActivities - **DECLARES_METHOD** -> MapActivities.MapActivities._MapActivities__onPeriodicTimer (Runtime class dictionary)
- MapActivities.MapActivities - **DECLARES_METHOD** -> MapActivities.MapActivities._MapActivities__startArenaPeriodSpecificActivities (Runtime class dictionary)
- MapActivities.MapActivities - **DECLARES_METHOD** -> MapActivities.MapActivities.start (Runtime class dictionary)
- MapActivities.MapActivities - **DECLARES_METHOD** -> MapActivities.MapActivities._MapActivities__setStartTimes (Runtime class dictionary)
- MapActivities.MapActivities - **DECLARES_METHOD** -> MapActivities.MapActivities._pauseActivityVisuals (Runtime class dictionary)
- MapActivities.MapActivities - **DECLARES_METHOD** -> MapActivities.MapActivities.generateArenaActivitiesTests (Runtime class dictionary)
- MapActivities.MapActivities - **DECLARES_METHOD** -> MapActivities.MapActivities.destroy (Runtime class dictionary)
- MapActivities.MapActivities - **DECLARES_METHOD** -> MapActivities.MapActivities._MapActivities__generateActivities (Runtime class dictionary)
- MapActivities.MapActivities - **DECLARES_METHOD** -> MapActivities.MapActivities._MapActivities__onAvatarBecomeNonPlayer (Runtime class dictionary)
- MapActivities.PixieBG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- MapActivities.PixieBG - **DECLARES_METHOD** -> MapActivities.PixieBG.onLoad (Runtime class dictionary)
- MapActivities.PixieBG - **DECLARES_METHOD** -> MapActivities.PixieBG.scale (Runtime class dictionary)
- MapActivities.PixieBG - **DECLARES_METHOD** -> MapActivities.PixieBG.force (Runtime class dictionary)
- MapActivities.PixieBG - **DECLARES_METHOD** -> MapActivities.PixieBG.enablePixie (Runtime class dictionary)
- MapActivities.PixieBG - **DECLARES_METHOD** -> MapActivities.PixieBG.clear (Runtime class dictionary)
- MapActivities.PixieBG - **DECLARES_METHOD** -> MapActivities.PixieBG.onPixieLoaded (Runtime class dictionary)
- MapActivities.PixieBG - **DECLARES_METHOD** -> MapActivities.PixieBG.stopEmission (Runtime class dictionary)
- MapActivities.PixieBG - **DECLARES_METHOD** -> MapActivities.PixieBG.stopLoading (Runtime class dictionary)
- MapActivities.PixieBG - **DECLARES_METHOD** -> MapActivities.PixieBG.destroy (Runtime class dictionary)
- MapActivities - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- MapActivities.BaseMapActivity - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- MapActivities.BaseMapActivity - **DECLARES_METHOD** -> MapActivities.BaseMapActivity.isOver (Runtime class dictionary)
- MapActivities.BaseMapActivity - **DECLARES_PROPERTY** -> MapActivities.BaseMapActivity.arenaPeriod (Runtime property descriptor)
- MapActivities.BaseMapActivity - **DECLARES_METHOD** -> MapActivities.BaseMapActivity.isVisualsPaused (Runtime class dictionary)
- MapActivities.BaseMapActivity - **DECLARES_METHOD** -> MapActivities.BaseMapActivity.resumeVisuals (Runtime class dictionary)
- MapActivities.BaseMapActivity - **DECLARES_METHOD** -> MapActivities.BaseMapActivity.stop (Runtime class dictionary)
- MapActivities.BaseMapActivity - **DECLARES_METHOD** -> MapActivities.BaseMapActivity._readInterval (Runtime class dictionary)
- MapActivities.BaseMapActivity - **DECLARES_METHOD** -> MapActivities.BaseMapActivity._readName (Runtime class dictionary)
- MapActivities.BaseMapActivity - **DECLARES_METHOD** -> MapActivities.BaseMapActivity.canPauseVisuals (Runtime class dictionary)
- MapActivities.BaseMapActivity - **DECLARES_METHOD** -> MapActivities.BaseMapActivity.canStart (Runtime class dictionary)
- MapActivities.BaseMapActivity - **DECLARES_METHOD** -> MapActivities.BaseMapActivity.isRepeating (Runtime class dictionary)
- MapActivities.BaseMapActivity - **DECLARES_METHOD** -> MapActivities.BaseMapActivity.pauseVisuals (Runtime class dictionary)
- MapActivities.BaseMapActivity - **DECLARES_PROPERTY** -> MapActivities.BaseMapActivity.name (Runtime property descriptor)
- MapActivities.BaseMapActivity - **DECLARES_METHOD** -> MapActivities.BaseMapActivity.create (Runtime class dictionary)
- MapActivities.BaseMapActivity - **DECLARES_METHOD** -> MapActivities.BaseMapActivity.start (Runtime class dictionary)
- MapActivities.BaseMapActivity - **DECLARES_METHOD** -> MapActivities.BaseMapActivity.canResumeVisuals (Runtime class dictionary)
- MapActivities.BaseMapActivity - **DECLARES_METHOD** -> MapActivities.BaseMapActivity.setStartTime (Runtime class dictionary)
- MapActivities.BaseMapActivity - **DECLARES_METHOD** -> MapActivities.BaseMapActivity.isActive (Runtime class dictionary)
- MapActivities.BaseMapActivity - **DECLARES_METHOD** -> MapActivities.BaseMapActivity.isPaused (Runtime class dictionary)
- MapActivities.BaseMapActivity - **DECLARES_METHOD** -> MapActivities.BaseMapActivity.destroy (Runtime class dictionary)
- MapActivities - **IMPORTS** -> sys (Runtime module namespace reference)
- MapActivities.ExplosionActivity - **INHERITS** -> MapActivities.BaseMapActivity (Runtime class __bases__)
- MapActivities.ExplosionActivity - **DECLARES_METHOD** -> MapActivities.ExplosionActivity.isOver (Runtime class dictionary)
- MapActivities.ExplosionActivity - **DECLARES_METHOD** -> MapActivities.ExplosionActivity.stop (Runtime class dictionary)
- MapActivities.ExplosionActivity - **DECLARES_METHOD** -> MapActivities.ExplosionActivity.canStart (Runtime class dictionary)
- MapActivities.ExplosionActivity - **DECLARES_METHOD** -> MapActivities.ExplosionActivity._ExplosionActivity__waitEnterWorld (Runtime class dictionary)
- MapActivities.ExplosionActivity - **DECLARES_METHOD** -> MapActivities.ExplosionActivity.isActive (Runtime class dictionary)
- MapActivities.ExplosionActivity - **DECLARES_METHOD** -> MapActivities.ExplosionActivity.setPeriod (Runtime class dictionary)
- MapActivities.ExplosionActivity - **DECLARES_METHOD** -> MapActivities.ExplosionActivity.pause (Runtime class dictionary)
- MapActivities.ExplosionActivity - **DECLARES_METHOD** -> MapActivities.ExplosionActivity.create (Runtime class dictionary)
- MapActivities.ExplosionActivity - **DECLARES_METHOD** -> MapActivities.ExplosionActivity._ExplosionActivity__update (Runtime class dictionary)
- MapActivities.ExplosionActivity - **DECLARES_METHOD** -> MapActivities.ExplosionActivity._ExplosionActivity__onModelLoaded (Runtime class dictionary)
- MapActivities.ExplosionActivity - **DECLARES_METHOD** -> MapActivities.ExplosionActivity.start (Runtime class dictionary)
- MapActivities.ExplosionActivity - **DECLARES_METHOD** -> MapActivities.ExplosionActivity.clampStartTime (Runtime class dictionary)
- MapActivities.ExplosionActivity - **DECLARES_METHOD** -> MapActivities.ExplosionActivity.setStartTime (Runtime class dictionary)
- MapActivities.ExplosionActivity - **DECLARES_METHOD** -> MapActivities.ExplosionActivity._ExplosionActivity__endEventCallback (Runtime class dictionary)
- MapActivities.ExplosionActivity - **DECLARES_METHOD** -> MapActivities.ExplosionActivity._ExplosionActivity__playSound (Runtime class dictionary)
- MapActivities.IMapActivities - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- MapActivities.IMapActivities - **DECLARES_METHOD** -> MapActivities.IMapActivities.start (Runtime class dictionary)
- MapActivities.IMapActivities - **DECLARES_METHOD** -> MapActivities.IMapActivities.setPauseVisuals (Runtime class dictionary)
- MapActivities.IMapActivities - **DECLARES_METHOD** -> MapActivities.IMapActivities.generateOfflineActivities (Runtime class dictionary)
- MapActivities.IMapActivities - **DECLARES_METHOD** -> MapActivities.IMapActivities.stop (Runtime class dictionary)
- MapActivities - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- MapActivities - **IMPORTS** -> random (Runtime module namespace reference)
- MapActivities - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- MapActivities - **IMPORTS** -> math (Runtime module namespace reference)
- MapActivities - **IMPORTS** -> BigWorld (Runtime module namespace reference)