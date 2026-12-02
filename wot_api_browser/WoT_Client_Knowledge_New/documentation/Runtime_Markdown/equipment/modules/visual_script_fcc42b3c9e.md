# visual_script

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/visual_script
- **Objects:** 83
- **Updated:** 2026-12-02 11:23:31

## Objects

### visual_script

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/visual_script/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ASPECT", 
    "CGFGameObjectContext", 
    "CrewContext", 
    "PerkContext", 
    "PerkNotifyState", 
    "VSBlockRegistrar", 
    "ability_common", 
    "absolute_import", 
    "arena_blocks", 
    "balance", 
    "battle_hints_common", 
    "bitmask_blocks_common", 
    "block", 
    "cgf_blocks", 
    "command_flow", 
    "commendations_common", 
    "context", 
    "contexts", 
    "debug_manager_blocks", 
    "debug_manager_blocks_base", 
    "dependency", 
    "dictionary_blocks", 
    "entity_blocks", 
    "example", 
    "g_blockRegistrar", 
    "general", 
    "misc", 
    "multi_plan_provider", 
    "plan_holder", 
    "plan_tags", 
    "pve_battle_hud_blocks", 
    "qa_blocks", 
    "qa_education_blocks", 
    "registrar", 
    "slot_types", 
    "tunable_event_block", 
    "type", 
    "vehicle_blocks", 
    "vehicle_blocks_bases", 
    "vehicle_mechanics_blocks"
  ]
}

### visual_script.ASPECT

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

### visual_script.CGFGameObjectContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getArena", 
    "getSelf", 
    "onGameObjectClick", 
    "onGameObjectHoverIn", 
    "onGameObjectHoverOut", 
    "onTriggerEvent"
  ], 
  "bases": [
    "visual_script.context.VScriptContext"
  ]
}

**Additional Topics:** Localization and Text

### visual_script.CGFGameObjectContext.getArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.CGFGameObjectContext"
}

**Additional Topics:** Battle Logic, Localization and Text

### visual_script.CGFGameObjectContext.getSelf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.CGFGameObjectContext"
}

**Additional Topics:** Localization and Text

### visual_script.CGFGameObjectContext.onGameObjectClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.CGFGameObjectContext"
}

**Additional Topics:** Localization and Text

### visual_script.CGFGameObjectContext.onGameObjectHoverIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.CGFGameObjectContext"
}

**Additional Topics:** Localization and Text

### visual_script.CGFGameObjectContext.onGameObjectHoverOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.CGFGameObjectContext"
}

**Additional Topics:** Localization and Text

### visual_script.CGFGameObjectContext.onTriggerEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.CGFGameObjectContext"
}

**Additional Topics:** Events and Handlers, Localization and Text

### visual_script.CrewContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getIsActive", 
    "needTankmanUpdate", 
    "setAmmoChangeFactorForVehicle", 
    "tankmanStatusChangedEffect"
  ], 
  "bases": [
    "visual_script.contexts.perks_context.PerkContext"
  ]
}

**Additional Topics:** Crew and Skills, Localization and Text

### visual_script.CrewContext.getIsActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.CrewContext"
}

**Additional Topics:** Crew and Skills, Localization and Text

### visual_script.CrewContext.needTankmanUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.CrewContext"
}

**Additional Topics:** Crew and Skills, Localization and Text, Vehicles

### visual_script.CrewContext.setAmmoChangeFactorForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.CrewContext"
}

**Additional Topics:** Crew and Skills, Localization and Text, Vehicles

### visual_script.CrewContext.tankmanStatusChangedEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Documentation:**

tankmanStatusChangedEffect

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.CrewContext"
}

**Additional Topics:** Crew and Skills, Visual Effects, Localization and Text, Vehicles

### visual_script.PerkContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "OnArenaOnBattleStart", 
    "OnEnemyDetected", 
    "OnInnerDeviceWasCrit", 
    "OnNoDamageShot", 
    "OnPerkRestarted", 
    "OnVehicleAssistIncrease", 
    "OnVehicleBlockDamage", 
    "OnVehicleChangeHealth", 
    "OnVehicleChangeShellsByClient", 
    "OnVehicleClipReload", 
    "OnVehicleDamageByEnemy", 
    "OnVehicleDeviceHealed", 
    "OnVehicleDeviceWasCrit", 
    "OnVehicleEquipmentActivated", 
    "OnVehicleEquipmentSwap", 
    "OnVehicleFireStarted", 
    "OnVehicleFireStopped", 
    "OnVehicleGunReloadFinished", 
    "OnVehicleInRange", 
    "OnVehicleOnTargetCrit", 
    "OnVehicleOnTargetKilled", 
    "OnVehicleRadioDistanceChange", 
    "OnVehicleShoot", 
    "OnVehicleShotDamagedEnemyVehicle", 
    "OnVehicleSixthSenseActivate", 
    "OnVehicleStartFwdMoving", 
    "OnVehicleStartMoving", 
    "OnVehicleStopFwdMoving", 
    "OnVehicleStopMoving", 
    "OnVehicleStun", 
    "OnVehicleStunOff", 
    "OnVehicleTankmanHealed", 
    "OnVehicleTankmanWasCrit", 
    "OnVehicleTotalDamageDealtIncrease", 
    "OnWitnessEnemyDamaged", 
    "addFactorModifier", 
    "dropAllPerkModifiers", 
    "getArena", 
    "getLevel", 
    "getPerkID", 
    "getSelf", 
    "getVehicle", 
    "getVehicleID", 
    "notifyOnClient", 
    "notifyOnClientRibbon", 
    "onVehicleDamageReceived", 
    "perkID", 
    "perkLevel", 
    "removeFactorModifiers", 
    "scopeID", 
    "setPerkLevel", 
    "vehicleID"
  ], 
  "bases": [
    "visual_script.context.VScriptContext"
  ]
}

**Additional Topics:** Crew and Skills, Localization and Text

### visual_script.PerkContext.OnArenaOnBattleStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnArenaOnBattleStart

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Battle Logic, Crew and Skills, Localization and Text

### visual_script.PerkContext.OnEnemyDetected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnEnemyDetected

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Detection and Visibility, Localization and Text

### visual_script.PerkContext.OnInnerDeviceWasCrit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnInnerDeviceWasCrit

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text

### visual_script.PerkContext.OnNoDamageShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnNoDamageShot

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Localization and Text

### visual_script.PerkContext.OnPerkRestarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnPerkRestarted

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text

### visual_script.PerkContext.OnVehicleAssistIncrease

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleAssistIncrease

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text, Vehicles

### visual_script.PerkContext.OnVehicleBlockDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleBlockDamage

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Localization and Text, Vehicles

### visual_script.PerkContext.OnVehicleChangeHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleChangeHealth

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Localization and Text, Vehicles

### visual_script.PerkContext.OnVehicleChangeShellsByClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleChangeShellsByClient

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Ballistics and Shells, Client-Server Communication, Crew and Skills, Localization and Text

### visual_script.PerkContext.OnVehicleClipReload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleClipReload

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text, Vehicles

### visual_script.PerkContext.OnVehicleDamageByEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleDamageByEnemy

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Localization and Text, Vehicles

### visual_script.PerkContext.OnVehicleDeviceHealed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleDeviceHealed

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text, Vehicles

### visual_script.PerkContext.OnVehicleDeviceWasCrit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleDeviceWasCrit

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text, Vehicles

### visual_script.PerkContext.OnVehicleEquipmentActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleEquipmentActivated

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text, Vehicles

### visual_script.PerkContext.OnVehicleEquipmentSwap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleEquipmentSwap

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text, Vehicles

### visual_script.PerkContext.OnVehicleFireStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleFireStarted

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text, Vehicles

### visual_script.PerkContext.OnVehicleFireStopped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleFireStopped

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text, Vehicles

### visual_script.PerkContext.OnVehicleGunReloadFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleGunReloadFinished

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text, Turrets and Guns, Vehicles

### visual_script.PerkContext.OnVehicleInRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleInRange

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text, Vehicles

### visual_script.PerkContext.OnVehicleOnTargetCrit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleOnTargetCrit

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text, Vehicles

### visual_script.PerkContext.OnVehicleOnTargetKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleOnTargetKilled

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text, Vehicles

### visual_script.PerkContext.OnVehicleRadioDistanceChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleRadioDistanceChange

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text, Vehicles

### visual_script.PerkContext.OnVehicleShoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleShoot

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text, Vehicles

### visual_script.PerkContext.OnVehicleShotDamagedEnemyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleShotDamagedEnemyVehicle

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Localization and Text, Vehicles

### visual_script.PerkContext.OnVehicleSixthSenseActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleSixthSenseActivate

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text, Vehicles

### visual_script.PerkContext.OnVehicleStartFwdMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleStartFwdMoving

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text, Vehicles

### visual_script.PerkContext.OnVehicleStartMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleStartMoving

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text, Vehicles

### visual_script.PerkContext.OnVehicleStopFwdMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleStopFwdMoving

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text, Vehicles

### visual_script.PerkContext.OnVehicleStopMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleStopMoving

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text, Vehicles

### visual_script.PerkContext.OnVehicleStun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleStun

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text, Vehicles

### visual_script.PerkContext.OnVehicleStunOff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleStunOff

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text, Vehicles

### visual_script.PerkContext.OnVehicleTankmanHealed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleTankmanHealed

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Vehicles, Crew and Skills, Localization and Text

### visual_script.PerkContext.OnVehicleTankmanWasCrit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleTankmanWasCrit

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Vehicles, Crew and Skills, Localization and Text

### visual_script.PerkContext.OnVehicleTotalDamageDealtIncrease

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnVehicleTotalDamageDealtIncrease

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Localization and Text, Vehicles

### visual_script.PerkContext.OnWitnessEnemyDamaged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

OnWitnessEnemyDamaged

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Localization and Text

### visual_script.PerkContext.addFactorModifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text

### visual_script.PerkContext.dropAllPerkModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text

### visual_script.PerkContext.getArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Battle Logic, Crew and Skills, Localization and Text

### visual_script.PerkContext.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text

### visual_script.PerkContext.getPerkID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text

### visual_script.PerkContext.getSelf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text

### visual_script.PerkContext.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text, Vehicles

### visual_script.PerkContext.getVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Vehicles, Crew and Skills, Localization and Text

### visual_script.PerkContext.notifyOnClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Events and Handlers, Localization and Text

### visual_script.PerkContext.notifyOnClientRibbon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Events and Handlers, Localization and Text

### visual_script.PerkContext.onVehicleDamageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_)

**Documentation:**

onVehicleDamageReceived

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Localization and Text, Vehicles

### visual_script.PerkContext.perkID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text

### visual_script.PerkContext.perkLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text

### visual_script.PerkContext.removeFactorModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text

### visual_script.PerkContext.scopeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text

### visual_script.PerkContext.setPerkLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Crew and Skills, Localization and Text

### visual_script.PerkContext.vehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.PerkContext"
}

**Additional Topics:** Vehicles, Crew and Skills, Localization and Text

### visual_script.PerkNotifyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

**Additional Topics:** Crew and Skills, Events and Handlers

### visual_script.PerkNotifyState.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkNotifyState"
}

**Additional Topics:** Crew and Skills, Events and Handlers

### visual_script.PerkNotifyState.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.PerkNotifyState"
}

**Additional Topics:** Crew and Skills, Events and Handlers

### visual_script.VSBlockRegistrar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "aspects", 
    "getBlocks", 
    "getContexts", 
    "getEnums", 
    "getStructs", 
    "getTypes", 
    "regBlock", 
    "regBlocksFromModule", 
    "regContext", 
    "regType", 
    "regTypesFromModule"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.VSBlockRegistrar.aspects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.VSBlockRegistrar"
}

### visual_script.VSBlockRegistrar.getBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.VSBlockRegistrar"
}

### visual_script.VSBlockRegistrar.getContexts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.VSBlockRegistrar"
}

**Additional Topics:** Localization and Text

### visual_script.VSBlockRegistrar.getEnums

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.VSBlockRegistrar"
}

### visual_script.VSBlockRegistrar.getStructs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.VSBlockRegistrar"
}

### visual_script.VSBlockRegistrar.getTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.VSBlockRegistrar"
}

### visual_script.VSBlockRegistrar.regBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, block)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.VSBlockRegistrar"
}

### visual_script.VSBlockRegistrar.regBlocksFromModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.VSBlockRegistrar"
}

### visual_script.VSBlockRegistrar.regContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.VSBlockRegistrar"
}

**Additional Topics:** Localization and Text

### visual_script.VSBlockRegistrar.regType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.VSBlockRegistrar"
}

### visual_script.VSBlockRegistrar.regTypesFromModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.VSBlockRegistrar"
}

### visual_script.g_blockRegistrar

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    {
      "name": "_domainBlocks", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_domainStructs", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_aspects", 
      "type": "__builtin__.set"
    }, 
    {
      "name": "_isEngineLoadContexts", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_isEngineLoadBlocks", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_isEngineLoadTypes", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_domainEnums", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_domainContexts", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_domainTypes", 
      "type": "__builtin__.list"
    }
  ], 
  "class": "visual_script.registrar.VSBlockRegistrar"
}

## Relationships

- visual_script.CrewContext - **INHERITS** -> visual_script.contexts.perks_context.PerkContext (Runtime class __bases__)
- visual_script.CrewContext - **DECLARES_METHOD** -> visual_script.CrewContext.setAmmoChangeFactorForVehicle (Runtime class dictionary)
- visual_script.CrewContext - **DECLARES_METHOD** -> visual_script.CrewContext.tankmanStatusChangedEffect (Runtime class dictionary)
- visual_script.CrewContext - **DECLARES_METHOD** -> visual_script.CrewContext.getIsActive (Runtime class dictionary)
- visual_script.CrewContext - **DECLARES_METHOD** -> visual_script.CrewContext.needTankmanUpdate (Runtime class dictionary)
- visual_script - **IMPORTS** -> visual_script.debug_manager_blocks_base (Runtime module namespace reference)
- visual_script - **IMPORTS** -> visual_script.qa_education_blocks (Runtime module namespace reference)
- visual_script - **IMPORTS** -> visual_script.command_flow (Runtime module namespace reference)
- visual_script - **IMPORTS** -> visual_script.bitmask_blocks_common (Runtime module namespace reference)
- visual_script - **IMPORTS** -> visual_script.misc (Runtime module namespace reference)
- visual_script - **IMPORTS** -> visual_script.general (Runtime module namespace reference)
- visual_script - **IMPORTS** -> visual_script.ability_common (Runtime module namespace reference)
- visual_script - **IMPORTS** -> visual_script.vehicle_blocks (Runtime module namespace reference)
- visual_script - **IMPORTS** -> visual_script.dictionary_blocks (Runtime module namespace reference)
- visual_script.PerkNotifyState - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.PerkNotifyState - **DECLARES_METHOD** -> visual_script.PerkNotifyState.vs_name (Runtime class dictionary)
- visual_script.PerkNotifyState - **DECLARES_METHOD** -> visual_script.PerkNotifyState.vs_enum (Runtime class dictionary)
- visual_script.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.CGFGameObjectContext - **INHERITS** -> visual_script.context.VScriptContext (Runtime class __bases__)
- visual_script.CGFGameObjectContext - **DECLARES_METHOD** -> visual_script.CGFGameObjectContext.onGameObjectClick (Runtime class dictionary)
- visual_script.CGFGameObjectContext - **DECLARES_METHOD** -> visual_script.CGFGameObjectContext.onTriggerEvent (Runtime class dictionary)
- visual_script.CGFGameObjectContext - **DECLARES_METHOD** -> visual_script.CGFGameObjectContext.getArena (Runtime class dictionary)
- visual_script.CGFGameObjectContext - **DECLARES_METHOD** -> visual_script.CGFGameObjectContext.getSelf (Runtime class dictionary)
- visual_script.CGFGameObjectContext - **DECLARES_METHOD** -> visual_script.CGFGameObjectContext.onGameObjectHoverOut (Runtime class dictionary)
- visual_script.CGFGameObjectContext - **DECLARES_METHOD** -> visual_script.CGFGameObjectContext.onGameObjectHoverIn (Runtime class dictionary)
- visual_script - **IMPORTS** -> visual_script.slot_types (Runtime module namespace reference)
- visual_script - **IMPORTS** -> visual_script.plan_holder (Runtime module namespace reference)
- visual_script - **IMPORTS** -> visual_script.qa_blocks (Runtime module namespace reference)
- visual_script - **IMPORTS** -> visual_script.tunable_event_block (Runtime module namespace reference)
- visual_script - **IMPORTS** -> visual_script.multi_plan_provider (Runtime module namespace reference)
- visual_script - **IMPORTS** -> visual_script.entity_blocks (Runtime module namespace reference)
- visual_script - **IMPORTS** -> visual_script.debug_manager_blocks (Runtime module namespace reference)
- visual_script.PerkContext - **INHERITS** -> visual_script.context.VScriptContext (Runtime class __bases__)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleStopFwdMoving (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnEnemyDetected (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleStartMoving (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_PROPERTY** -> visual_script.PerkContext.vehicleID (Runtime property descriptor)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleSixthSenseActivate (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleStunOff (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.getArena (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleShoot (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleChangeShellsByClient (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleOnTargetKilled (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.getVehicle (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_PROPERTY** -> visual_script.PerkContext.perkLevel (Runtime property descriptor)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleInRange (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnInnerDeviceWasCrit (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleBlockDamage (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.dropAllPerkModifiers (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleChangeHealth (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleEquipmentSwap (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.getLevel (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleAssistIncrease (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.setPerkLevel (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnPerkRestarted (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleGunReloadFinished (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.getPerkID (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleClipReload (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleDeviceWasCrit (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleTankmanWasCrit (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnArenaOnBattleStart (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleFireStarted (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.removeFactorModifiers (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleShotDamagedEnemyVehicle (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleEquipmentActivated (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleOnTargetCrit (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnWitnessEnemyDamaged (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleDamageByEnemy (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.notifyOnClient (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.onVehicleDamageReceived (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.getVehicleID (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleStartFwdMoving (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleTankmanHealed (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_PROPERTY** -> visual_script.PerkContext.perkID (Runtime property descriptor)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleDeviceHealed (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.getSelf (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleStun (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleRadioDistanceChange (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_PROPERTY** -> visual_script.PerkContext.scopeID (Runtime property descriptor)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnNoDamageShot (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleFireStopped (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.notifyOnClientRibbon (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleStopMoving (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.OnVehicleTotalDamageDealtIncrease (Runtime class dictionary)
- visual_script.PerkContext - **DECLARES_METHOD** -> visual_script.PerkContext.addFactorModifier (Runtime class dictionary)
- visual_script - **IMPORTS** -> visual_script.dependency (Runtime module namespace reference)
- visual_script - **IMPORTS** -> visual_script.contexts (Runtime module namespace reference)
- visual_script - **IMPORTS** -> visual_script.commendations_common (Runtime module namespace reference)
- visual_script - **IMPORTS** -> visual_script.pve_battle_hud_blocks (Runtime module namespace reference)
- visual_script - **IMPORTS** -> visual_script.vehicle_blocks_bases (Runtime module namespace reference)
- visual_script - **IMPORTS** -> visual_script.cgf_blocks (Runtime module namespace reference)
- visual_script.VSBlockRegistrar - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script.VSBlockRegistrar.regTypesFromModule (Runtime class dictionary)
- visual_script.VSBlockRegistrar - **DECLARES_PROPERTY** -> visual_script.VSBlockRegistrar.aspects (Runtime property descriptor)
- visual_script.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script.VSBlockRegistrar.regBlocksFromModule (Runtime class dictionary)
- visual_script.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script.VSBlockRegistrar.getEnums (Runtime class dictionary)
- visual_script.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script.VSBlockRegistrar.regBlock (Runtime class dictionary)
- visual_script.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script.VSBlockRegistrar.getStructs (Runtime class dictionary)
- visual_script.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script.VSBlockRegistrar.getContexts (Runtime class dictionary)
- visual_script.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script.VSBlockRegistrar.regType (Runtime class dictionary)
- visual_script.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script.VSBlockRegistrar.getTypes (Runtime class dictionary)
- visual_script.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script.VSBlockRegistrar.regContext (Runtime class dictionary)
- visual_script.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script.VSBlockRegistrar.getBlocks (Runtime class dictionary)
- visual_script - **IMPORTS** -> visual_script.plan_tags (Runtime module namespace reference)
- visual_script - **IMPORTS** -> visual_script.registrar (Runtime module namespace reference)
- visual_script - **IMPORTS** -> visual_script.arena_blocks (Runtime module namespace reference)
- visual_script - **IMPORTS** -> visual_script.context (Runtime module namespace reference)
- visual_script - **EXPOSES_RUNTIME_INSTANCE** -> visual_script.registrar.VSBlockRegistrar (Instance found in module global namespace)
- visual_script - **IMPORTS** -> visual_script.battle_hints_common (Runtime module namespace reference)
- visual_script - **IMPORTS** -> visual_script.balance (Runtime module namespace reference)
- visual_script - **IMPORTS** -> visual_script.type (Runtime module namespace reference)
- visual_script - **IMPORTS** -> visual_script.example (Runtime module namespace reference)
- visual_script - **IMPORTS** -> visual_script.block (Runtime module namespace reference)
- visual_script - **IMPORTS** -> visual_script.vehicle_mechanics_blocks (Runtime module namespace reference)