# arena_component_system.arena_equipment_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/arena_component_system.arena_equipment_component
- **Objects:** 143
- **Updated:** 2026-12-02 10:57:25

## Objects

### arena_component_system.arena_equipment_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/arena_component_system/arena_equipment_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "ARENA_SYNC_OBJECTS", 
    "ArenaEquipmentComponent", 
    "BattleRoyaleEquipments", 
    "BigWorld", 
    "CGF", 
    "CONST_CONTAINER", 
    "CTRL_MODE_NAME", 
    "CallbackDelayer", 
    "ClientArenaComponent", 
    "Effect", 
    "EffectData", 
    "FEEDBACK_EVENT_ID", 
    "FireCircleAffectComponent", 
    "HealPointArgs", 
    "HealPointArgsAdapter", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "InspireArgs", 
    "InspireArgsAdapter", 
    "LOG_ERROR_DEV", 
    "RepairAffectComponent", 
    "SmokeScreen", 
    "TrapAffectComponent", 
    "VEHICLE_VIEW_STATE", 
    "_EQUIPMENT_AFFECT_COMPONENTS", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "logging", 
    "makeVehicleEntityMP", 
    "namedtuple", 
    "partial", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.ARENA_GUI_TYPE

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.ARENA_SYNC_OBJECTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BR_DEATH_ZONE", 
    "FRONT_LINE", 
    "OVERTIME", 
    "PLAYER_GROUP", 
    "PLAYER_RANK", 
    "RESPAWN", 
    "SECTOR", 
    "SMOKE"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_ArenaEquipmentComponent__checkAffectComponent", 
    "_ArenaEquipmentComponent__doUpdateSmokePostEffect", 
    "_ArenaEquipmentComponent__dynamicObjectsCache", 
    "_ArenaEquipmentComponent__evaluateEffectSourceData", 
    "_ArenaEquipmentComponent__evaluateExposedData", 
    "_ArenaEquipmentComponent__getMotor", 
    "_ArenaEquipmentComponent__onCameraChanged", 
    "_ArenaEquipmentComponent__onSmokeScreenUpdated", 
    "_ArenaEquipmentComponent__onVehicleStateUpdated", 
    "_ArenaEquipmentComponent__removeEffect", 
    "_ArenaEquipmentComponent__restartEffectData", 
    "_ArenaEquipmentComponent__subscribe", 
    "_ArenaEquipmentComponent__unsubscribe", 
    "_ArenaEquipmentComponent__updateExposedToEffect", 
    "_ArenaEquipmentComponent__updateSmokePostEffect", 
    "_updateEffectSource", 
    "activate", 
    "deactivate", 
    "removeHealPoint", 
    "removeInspire", 
    "removeRepairPoint", 
    "sessionProvider", 
    "updateDebuff", 
    "updateHealOverTime", 
    "updateHealing", 
    "updateHealingSource", 
    "updateInspired", 
    "updateInspiringSource"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__checkAffectComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, affectComponentType, isInfluenceZone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__doUpdateSmokePostEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent"
}

**Additional Topics:** Visual Effects, Battle Logic, Entities and Components, User Interface

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__evaluateEffectSourceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, period, effect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__evaluateExposedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, period, effect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__getMotor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__onCameraChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent"
}

**Additional Topics:** Battle Logic, Camera and View, Entities and Components, User Interface

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__onSmokeScreenUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent"
}

**Additional Topics:** User Interface, Battle Logic, Visual Effects, Entities and Components

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__removeEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId, effect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__restartEffectData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__updateExposedToEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, senderKey, startTime, endTime, inactivationStartTime, inactivationEndTime, primary, equipmentID, effect, isInfluenceZone, inactivationSource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__updateSmokePostEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent"
}

**Additional Topics:** Visual Effects, Battle Logic, Entities and Components, User Interface

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._updateEffectSource

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent.removeHealPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent.removeInspire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent.removeRepairPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent.updateDebuff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, equipmentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent.updateHealOverTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, senderKey, startTime, endTime, inactivationStartTime, inactivationEndTime, isInfluenceZone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent.updateHealing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, senderKey, startTime, endTime, inactivationStartTime, inactivationEndTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent.updateHealingSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, startTime, endTime, inactivationDelay, healingSourceRadius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent.updateInspired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, startTime, endTime, inactivationStartTime, inactivationEndTime, primary, equipmentID, inactivationSource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent.updateInspiringSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, startTime, endTime, inactivationDelay, inspireSourceRadius, equipmentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.BattleRoyaleEquipments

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.CTRL_MODE_NAME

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### arena_component_system.arena_equipment_component.CallbackDelayer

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

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Events and Handlers

### arena_component_system.arena_equipment_component.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Events and Handlers

### arena_component_system.arena_equipment_component.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Events and Handlers

### arena_component_system.arena_equipment_component.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Events and Handlers

### arena_component_system.arena_equipment_component.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Damage and Destruction, Entities and Components

### arena_component_system.arena_equipment_component.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Events and Handlers

### arena_component_system.arena_equipment_component.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Events and Handlers

### arena_component_system.arena_equipment_component.ClientArenaComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "addSyncDataCallback", 
    "destroy", 
    "getSyncDataObjectData", 
    "removeSyncDataCallback", 
    "update"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### arena_component_system.arena_equipment_component.ClientArenaComponent.addSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### arena_component_system.arena_equipment_component.ClientArenaComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ClientArenaComponent"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Damage and Destruction, Entities and Components

### arena_component_system.arena_equipment_component.ClientArenaComponent.getSyncDataObjectData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Entities and Components, User Interface

### arena_component_system.arena_equipment_component.ClientArenaComponent.removeSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### arena_component_system.arena_equipment_component.ClientArenaComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateType, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.ClientArenaComponent"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### arena_component_system.arena_equipment_component.Effect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### arena_component_system.arena_equipment_component.Effect.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.Effect"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Visual Effects, Entities and Components

### arena_component_system.arena_equipment_component.EffectData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "EFFECT_PERIOD", 
    "TimerTuple", 
    "_EffectData__invokeCallback", 
    "_EffectData__sessionProvider", 
    "cancelCallback", 
    "destroy", 
    "getNextPeriodAndStartTime", 
    "isActive", 
    "setNextCallback", 
    "updateTerrainCircle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### arena_component_system.arena_equipment_component.EffectData.EFFECT_PERIOD

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.EffectData"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### arena_component_system.arena_equipment_component.EffectData.TimerTuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

TimerTuple(period, callbackID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.EffectData"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Visual Effects, Entities and Components

### arena_component_system.arena_equipment_component.EffectData._EffectData__invokeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.EffectData"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Visual Effects, Entities and Components

### arena_component_system.arena_equipment_component.EffectData.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.EffectData"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Visual Effects, Entities and Components

### arena_component_system.arena_equipment_component.EffectData.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.EffectData"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Visual Effects, Entities and Components

### arena_component_system.arena_equipment_component.EffectData.getNextPeriodAndStartTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.EffectData"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### arena_component_system.arena_equipment_component.EffectData.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.EffectData"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### arena_component_system.arena_equipment_component.EffectData.setNextCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.EffectData"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Visual Effects, Entities and Components

### arena_component_system.arena_equipment_component.EffectData.updateTerrainCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.EffectData"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### arena_component_system.arena_equipment_component.FEEDBACK_EVENT_ID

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

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### arena_component_system.arena_equipment_component.FireCircleAffectComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "AffectComponent.AffectComponent"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.HealPointArgs

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

HealPointArgs(isSourceVehicle, isInactivation, endTime, duration, senderKey)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "duration", 
    "endTime", 
    "isInactivation", 
    "isSourceVehicle", 
    "senderKey"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.HealPointArgs._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.HealPointArgs"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.HealPointArgs._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new HealPointArgs object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.HealPointArgs"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.HealPointArgs._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new HealPointArgs object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.HealPointArgs"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.HealPointArgs.duration

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.HealPointArgs"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.HealPointArgs.endTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.HealPointArgs"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.HealPointArgs.isInactivation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.HealPointArgs"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.HealPointArgs.isSourceVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.HealPointArgs"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.HealPointArgs.senderKey

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.HealPointArgs"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.HealPointArgsAdapter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "arena_component_system.arena_equipment_component.HealPointArgs"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache.getFeaturesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### arena_component_system.arena_equipment_component.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface, Entities and Components, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Controls and Input

### arena_component_system.arena_equipment_component.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface, Entities and Components, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface, Entities and Components, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface, Entities and Components, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### arena_component_system.arena_equipment_component.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### arena_component_system.arena_equipment_component.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### arena_component_system.arena_equipment_component.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Ballistics and Shells, Entities and Components, User Interface

### arena_component_system.arena_equipment_component.InspireArgs

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

InspireArgs(isSourceVehicle, isInactivation, endTime, duration, primary, equipmentID)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "duration", 
    "endTime", 
    "equipmentID", 
    "isInactivation", 
    "isSourceVehicle", 
    "primary"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.InspireArgs._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.InspireArgs"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.InspireArgs._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new InspireArgs object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.InspireArgs"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.InspireArgs._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new InspireArgs object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.InspireArgs"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.InspireArgs.duration

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.InspireArgs"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.InspireArgs.endTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.InspireArgs"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.InspireArgs.equipmentID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.InspireArgs"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.InspireArgs.isInactivation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.InspireArgs"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.InspireArgs.isSourceVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.InspireArgs"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.InspireArgs.primary

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.InspireArgs"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.InspireArgsAdapter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "arena_component_system.arena_equipment_component.InspireArgs"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.LOG_ERROR_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.RepairAffectComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_RepairAffectComponent__guiSessionProvider"
  ], 
  "bases": [
    "AffectComponent.AffectComponent"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.SmokeScreen

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SmokeScreen__loadSmokeScreen", 
    "_SmokeScreen__stopSmokeScreen", 
    "activeVignetteEquipmentID", 
    "enableSmokePostEffect", 
    "renderSettings", 
    "stop", 
    "vignetteEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Visual Effects, Entities and Components

### arena_component_system.arena_equipment_component.SmokeScreen._SmokeScreen__loadSmokeScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentID, position, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.SmokeScreen"
}

**Additional Topics:** User Interface, Battle Logic, Visual Effects, Entities and Components

### arena_component_system.arena_equipment_component.SmokeScreen._SmokeScreen__stopSmokeScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.SmokeScreen"
}

**Additional Topics:** User Interface, Battle Logic, Visual Effects, Entities and Components

### arena_component_system.arena_equipment_component.SmokeScreen.enableSmokePostEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.SmokeScreen"
}

**Additional Topics:** Visual Effects, User Interface, Battle Logic, Entities and Components

### arena_component_system.arena_equipment_component.SmokeScreen.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_equipment_component.SmokeScreen"
}

**Additional Topics:** User Interface, Battle Logic, Visual Effects, Entities and Components

### arena_component_system.arena_equipment_component.TrapAffectComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_TrapAffectComponent__guiSessionProvider"
  ], 
  "bases": [
    "AffectComponent.AffectComponent"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.VEHICLE_VIEW_STATE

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

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Platform and System Integration

### arena_component_system.arena_equipment_component._logger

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Logging and Diagnostics

### arena_component_system.arena_equipment_component.makeVehicleEntityMP

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components

### arena_component_system.arena_equipment_component.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### arena_component_system.arena_equipment_component.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Platform and System Integration

### arena_component_system.arena_equipment_component.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Platform and System Integration

## Relationships

- arena_component_system.arena_equipment_component.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.arena_equipment_component.BattleRoyaleEquipments - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.arena_equipment_component.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.arena_equipment_component.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.arena_equipment_component.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- arena_component_system.arena_equipment_component.CallbackDelayer - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- arena_component_system.arena_equipment_component.CallbackDelayer - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.CallbackDelayer.delayCallback (Runtime class dictionary)
- arena_component_system.arena_equipment_component.CallbackDelayer - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- arena_component_system.arena_equipment_component.CallbackDelayer - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- arena_component_system.arena_equipment_component.CallbackDelayer - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.CallbackDelayer.destroy (Runtime class dictionary)
- arena_component_system.arena_equipment_component.CallbackDelayer - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.CallbackDelayer.stopCallback (Runtime class dictionary)
- arena_component_system.arena_equipment_component.RepairAffectComponent - **INHERITS** -> AffectComponent.AffectComponent (Runtime class __bases__)
- arena_component_system.arena_equipment_component.SmokeScreen - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.arena_equipment_component.SmokeScreen - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.SmokeScreen.stop (Runtime class dictionary)
- arena_component_system.arena_equipment_component.SmokeScreen - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.SmokeScreen._SmokeScreen__loadSmokeScreen (Runtime class dictionary)
- arena_component_system.arena_equipment_component.SmokeScreen - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.SmokeScreen._SmokeScreen__stopSmokeScreen (Runtime class dictionary)
- arena_component_system.arena_equipment_component.SmokeScreen - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.SmokeScreen.enableSmokePostEffect (Runtime class dictionary)
- arena_component_system.arena_equipment_component - **IMPORTS** -> logging (Runtime module namespace reference)
- arena_component_system.arena_equipment_component.HealPointArgs - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- arena_component_system.arena_equipment_component.HealPointArgs - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.HealPointArgs._make (Runtime class dictionary)
- arena_component_system.arena_equipment_component.HealPointArgs - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.HealPointArgs._replace (Runtime class dictionary)
- arena_component_system.arena_equipment_component.HealPointArgs - **DECLARES_PROPERTY** -> arena_component_system.arena_equipment_component.HealPointArgs.endTime (Runtime property descriptor)
- arena_component_system.arena_equipment_component.HealPointArgs - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.HealPointArgs._asdict (Runtime class dictionary)
- arena_component_system.arena_equipment_component.HealPointArgs - **DECLARES_PROPERTY** -> arena_component_system.arena_equipment_component.HealPointArgs.duration (Runtime property descriptor)
- arena_component_system.arena_equipment_component.HealPointArgs - **DECLARES_PROPERTY** -> arena_component_system.arena_equipment_component.HealPointArgs.isSourceVehicle (Runtime property descriptor)
- arena_component_system.arena_equipment_component.HealPointArgs - **DECLARES_PROPERTY** -> arena_component_system.arena_equipment_component.HealPointArgs.isInactivation (Runtime property descriptor)
- arena_component_system.arena_equipment_component.HealPointArgs - **DECLARES_PROPERTY** -> arena_component_system.arena_equipment_component.HealPointArgs.senderKey (Runtime property descriptor)
- arena_component_system.arena_equipment_component.TrapAffectComponent - **INHERITS** -> AffectComponent.AffectComponent (Runtime class __bases__)
- arena_component_system.arena_equipment_component.FEEDBACK_EVENT_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.arena_equipment_component - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- arena_component_system.arena_equipment_component.InspireArgsAdapter - **INHERITS** -> arena_component_system.arena_equipment_component.InspireArgs (Runtime class __bases__)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ArenaEquipmentComponent.activate (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__onSmokeScreenUpdated (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ArenaEquipmentComponent.removeInspire (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__checkAffectComponent (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ArenaEquipmentComponent.updateHealOverTime (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__evaluateExposedData (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__onVehicleStateUpdated (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__updateSmokePostEffect (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__removeEffect (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ArenaEquipmentComponent.updateHealing (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ArenaEquipmentComponent.updateInspiringSource (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ArenaEquipmentComponent._updateEffectSource (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ArenaEquipmentComponent.updateDebuff (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ArenaEquipmentComponent.updateInspired (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__subscribe (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ArenaEquipmentComponent.removeHealPoint (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__onCameraChanged (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ArenaEquipmentComponent.deactivate (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__unsubscribe (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__doUpdateSmokePostEffect (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ArenaEquipmentComponent.removeRepairPoint (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__updateExposedToEffect (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__evaluateEffectSourceData (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ArenaEquipmentComponent.updateHealingSource (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__restartEffectData (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__getMotor (Runtime class dictionary)
- arena_component_system.arena_equipment_component.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.arena_equipment_component.CONST_CONTAINER - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- arena_component_system.arena_equipment_component.CONST_CONTAINER - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- arena_component_system.arena_equipment_component.CONST_CONTAINER - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.CONST_CONTAINER.getIterator (Runtime class dictionary)
- arena_component_system.arena_equipment_component.CONST_CONTAINER - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.CONST_CONTAINER.hasValue (Runtime class dictionary)
- arena_component_system.arena_equipment_component.CONST_CONTAINER - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.CONST_CONTAINER.ALL (Runtime class dictionary)
- arena_component_system.arena_equipment_component.CONST_CONTAINER - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.CONST_CONTAINER.hasKey (Runtime class dictionary)
- arena_component_system.arena_equipment_component.FireCircleAffectComponent - **INHERITS** -> AffectComponent.AffectComponent (Runtime class __bases__)
- arena_component_system.arena_equipment_component - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- arena_component_system.arena_equipment_component - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- arena_component_system.arena_equipment_component.Effect - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.arena_equipment_component.Effect - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.Effect.destroy (Runtime class dictionary)
- arena_component_system.arena_equipment_component.InspireArgs - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- arena_component_system.arena_equipment_component.InspireArgs - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.InspireArgs._make (Runtime class dictionary)
- arena_component_system.arena_equipment_component.InspireArgs - **DECLARES_PROPERTY** -> arena_component_system.arena_equipment_component.InspireArgs.primary (Runtime property descriptor)
- arena_component_system.arena_equipment_component.InspireArgs - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.InspireArgs._replace (Runtime class dictionary)
- arena_component_system.arena_equipment_component.InspireArgs - **DECLARES_PROPERTY** -> arena_component_system.arena_equipment_component.InspireArgs.endTime (Runtime property descriptor)
- arena_component_system.arena_equipment_component.InspireArgs - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.InspireArgs._asdict (Runtime class dictionary)
- arena_component_system.arena_equipment_component.InspireArgs - **DECLARES_PROPERTY** -> arena_component_system.arena_equipment_component.InspireArgs.duration (Runtime property descriptor)
- arena_component_system.arena_equipment_component.InspireArgs - **DECLARES_PROPERTY** -> arena_component_system.arena_equipment_component.InspireArgs.isSourceVehicle (Runtime property descriptor)
- arena_component_system.arena_equipment_component.InspireArgs - **DECLARES_PROPERTY** -> arena_component_system.arena_equipment_component.InspireArgs.isInactivation (Runtime property descriptor)
- arena_component_system.arena_equipment_component.InspireArgs - **DECLARES_PROPERTY** -> arena_component_system.arena_equipment_component.InspireArgs.equipmentID (Runtime property descriptor)
- arena_component_system.arena_equipment_component - **IMPORTS** -> CGF (Runtime module namespace reference)
- arena_component_system.arena_equipment_component.EffectData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.arena_equipment_component.EffectData - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.EffectData.cancelCallback (Runtime class dictionary)
- arena_component_system.arena_equipment_component.EffectData - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.EffectData._EffectData__invokeCallback (Runtime class dictionary)
- arena_component_system.arena_equipment_component.EffectData - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.EffectData.updateTerrainCircle (Runtime class dictionary)
- arena_component_system.arena_equipment_component.EffectData - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.EffectData.setNextCallback (Runtime class dictionary)
- arena_component_system.arena_equipment_component.EffectData - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.EffectData.getNextPeriodAndStartTime (Runtime class dictionary)
- arena_component_system.arena_equipment_component.EffectData - **DECLARES_PROPERTY** -> arena_component_system.arena_equipment_component.EffectData.isActive (Runtime property descriptor)
- arena_component_system.arena_equipment_component.EffectData - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.EffectData.destroy (Runtime class dictionary)
- arena_component_system.arena_equipment_component.EffectData - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.EffectData.EFFECT_PERIOD (Runtime class dictionary)
- arena_component_system.arena_equipment_component.EffectData - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.EffectData.TimerTuple (Runtime class dictionary)
- arena_component_system.arena_equipment_component - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.dynamic (Runtime property descriptor)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.battleCache (Runtime property descriptor)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.start (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.exit (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.stop (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.shared (Runtime property descriptor)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.invitations (Runtime property descriptor)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.getCtx (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- arena_component_system.arena_equipment_component.HealPointArgsAdapter - **INHERITS** -> arena_component_system.arena_equipment_component.HealPointArgs (Runtime class __bases__)
- arena_component_system.arena_equipment_component.ClientArenaComponent - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- arena_component_system.arena_equipment_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ClientArenaComponent.destroy (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ClientArenaComponent.update (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.arena_equipment_component.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)
- arena_component_system.arena_equipment_component - **IMPORTS** -> BigWorld (Runtime module namespace reference)