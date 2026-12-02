# visual_script_client

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/visual_script_client
- **Objects:** 74
- **Updated:** 2026-12-02 11:23:35

## Objects

### visual_script_client

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/visual_script_client/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "ASPECT", 
    "AbilityContextClient", 
    "EntityContextClient", 
    "IS_UE_EDITOR", 
    "IS_VS_EDITOR", 
    "SoundNotificationsContext", 
    "VSBlockRegistrar", 
    "VehicleContextClient", 
    "absolute_import", 
    "arena_blocks", 
    "battle_hints_blocks", 
    "battle_hud_block", 
    "bitmask_blocks", 
    "camera_blocks", 
    "cgf_blocks", 
    "contexts", 
    "event_platform_blocks", 
    "g_blockRegistrar", 
    "game_settings_blocks", 
    "gameplay_logic_blocks", 
    "pet_system_blocks", 
    "platoon_blocks", 
    "player_blocks", 
    "pve_battle_hud_blocks", 
    "pve_common", 
    "registerContext", 
    "registerForClient", 
    "registerForGeneral", 
    "registerForUEEditor", 
    "registerForVSEditor", 
    "scene_blocks", 
    "sound_blocks", 
    "triggers_blocks", 
    "vehicle_blocks", 
    "vehicle_common", 
    "vehicle_mechanics_blocks", 
    "vehicle_mechanics_common"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.ASPECT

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

**Additional Topics:** Equipment and Consumables

### visual_script_client.AbilityContextClient

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "active", 
    "canActive", 
    "cleanup", 
    "cooldown", 
    "deploying", 
    "exhausted", 
    "getEquipmentName", 
    "interrupted", 
    "notrunning", 
    "onSetErrorState", 
    "preparing", 
    "ready", 
    "setCanActivate", 
    "setErrorKey", 
    "startupCooldown", 
    "unavailable"
  ], 
  "bases": [
    "visual_script_client.contexts.vehicle_context.VehicleContextClient"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.AbilityContextClient.active

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.AbilityContextClient"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.AbilityContextClient.canActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.AbilityContextClient"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.AbilityContextClient.cleanup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.AbilityContextClient"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.AbilityContextClient.cooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.AbilityContextClient"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.AbilityContextClient.deploying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.AbilityContextClient"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.AbilityContextClient.exhausted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.AbilityContextClient"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.AbilityContextClient.getEquipmentName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.AbilityContextClient"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.AbilityContextClient.interrupted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.AbilityContextClient"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.AbilityContextClient.notrunning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.AbilityContextClient"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.AbilityContextClient.onSetErrorState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.AbilityContextClient"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.AbilityContextClient.preparing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.AbilityContextClient"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.AbilityContextClient.ready

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.AbilityContextClient"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.AbilityContextClient.setCanActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.AbilityContextClient"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.AbilityContextClient.setErrorKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.AbilityContextClient"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.AbilityContextClient.startupCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.AbilityContextClient"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.AbilityContextClient.unavailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.AbilityContextClient"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.EntityContextClient

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "getSelf"
  ], 
  "bases": [
    "visual_script.context.VScriptContext"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Localization and Text

### visual_script_client.EntityContextClient.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.EntityContextClient"
}

**Additional Topics:** BigWorld Engine, Damage and Destruction, Entities and Components, Equipment and Consumables

### visual_script_client.EntityContextClient.getSelf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.EntityContextClient"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Localization and Text

### visual_script_client.IS_UE_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.IS_VS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.SoundNotificationsContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "clearQueue", 
    "destroy", 
    "getCircumstanceIndex", 
    "getCircumstanceInfoBool", 
    "getCircumstanceInfoInt", 
    "getCircumstanceInfoString", 
    "getEventInfoBool", 
    "getEventInfoFloat", 
    "getEventInfoInt", 
    "getEventInfoString", 
    "getEventInfoStringArray", 
    "getFirstQueueEvent", 
    "getPlayingEventBoundVehicle", 
    "getPlayingEventIs2D", 
    "getPlayingEventName", 
    "getPlayingEventPosition", 
    "getPlayingEventVehicle", 
    "getSoundNotifications", 
    "log", 
    "onAddQueueEvent", 
    "onNotificationBegins", 
    "onPlayQueueEvent", 
    "playNextQueueEvent", 
    "replayLastQueueEvent", 
    "setCircumstanceGroupWeight", 
    "setCircumstanceWeight", 
    "setEventCooldown", 
    "setEventPriority"
  ], 
  "bases": [
    "visual_script.context.VScriptContext"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text, Social Features and Communication

### visual_script_client.SoundNotificationsContext.clearQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text, Matchmaker and Matchmaking

### visual_script_client.SoundNotificationsContext.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Equipment and Consumables, Localization and Text

### visual_script_client.SoundNotificationsContext.getCircumstanceIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text, Social Features and Communication

### visual_script_client.SoundNotificationsContext.getCircumstanceInfoBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text, Social Features and Communication

### visual_script_client.SoundNotificationsContext.getCircumstanceInfoInt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text, Social Features and Communication

### visual_script_client.SoundNotificationsContext.getCircumstanceInfoString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text, Social Features and Communication

### visual_script_client.SoundNotificationsContext.getEventInfoBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Localization and Text

### visual_script_client.SoundNotificationsContext.getEventInfoFloat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Localization and Text

### visual_script_client.SoundNotificationsContext.getEventInfoInt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Localization and Text

### visual_script_client.SoundNotificationsContext.getEventInfoString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Localization and Text

### visual_script_client.SoundNotificationsContext.getEventInfoStringArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Localization and Text

### visual_script_client.SoundNotificationsContext.getFirstQueueEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Localization and Text

### visual_script_client.SoundNotificationsContext.getPlayingEventBoundVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Localization and Text

### visual_script_client.SoundNotificationsContext.getPlayingEventIs2D

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Localization and Text

### visual_script_client.SoundNotificationsContext.getPlayingEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Localization and Text

### visual_script_client.SoundNotificationsContext.getPlayingEventPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Localization and Text

### visual_script_client.SoundNotificationsContext.getPlayingEventVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Localization and Text

### visual_script_client.SoundNotificationsContext.getSoundNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text, Social Features and Communication

### visual_script_client.SoundNotificationsContext.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text, Logging and Diagnostics

### visual_script_client.SoundNotificationsContext.onAddQueueEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Localization and Text

### visual_script_client.SoundNotificationsContext.onNotificationBegins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text, Social Features and Communication

### visual_script_client.SoundNotificationsContext.onPlayQueueEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Localization and Text

### visual_script_client.SoundNotificationsContext.playNextQueueEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Localization and Text

### visual_script_client.SoundNotificationsContext.replayLastQueueEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Localization and Text

### visual_script_client.SoundNotificationsContext.setCircumstanceGroupWeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text, Social Features and Communication

### visual_script_client.SoundNotificationsContext.setCircumstanceWeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text, Social Features and Communication

### visual_script_client.SoundNotificationsContext.setEventCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Localization and Text

### visual_script_client.SoundNotificationsContext.setEventPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.SoundNotificationsContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Localization and Text

### visual_script_client.VSBlockRegistrar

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

**Additional Topics:** Equipment and Consumables

### visual_script_client.VSBlockRegistrar.aspects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.VSBlockRegistrar.getBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.VSBlockRegistrar.getContexts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.VSBlockRegistrar.getEnums

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.VSBlockRegistrar.getStructs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.VSBlockRegistrar.getTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.VSBlockRegistrar.regBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, block)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.VSBlockRegistrar.regBlocksFromModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.VSBlockRegistrar.regContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.VSBlockRegistrar.regType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.VSBlockRegistrar.regTypesFromModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.VehicleContextClient

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "getSelf"
  ], 
  "bases": [
    "visual_script.context.VScriptContext"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script_client.VehicleContextClient.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.VehicleContextClient"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Vehicles

### visual_script_client.VehicleContextClient.getSelf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.VehicleContextClient"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script_client.g_blockRegistrar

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

**Additional Topics:** Equipment and Consumables

### visual_script_client.registerContext

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.registerForClient

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.registerForGeneral

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.registerForUEEditor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.registerForVSEditor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- visual_script_client.EntityContextClient - **INHERITS** -> visual_script.context.VScriptContext (Runtime class __bases__)
- visual_script_client.EntityContextClient - **DECLARES_METHOD** -> visual_script_client.EntityContextClient.destroy (Runtime class dictionary)
- visual_script_client.EntityContextClient - **DECLARES_METHOD** -> visual_script_client.EntityContextClient.getSelf (Runtime class dictionary)
- visual_script_client - **IMPORTS** -> visual_script_client.camera_blocks (Runtime module namespace reference)
- visual_script_client - **IMPORTS** -> visual_script_client.triggers_blocks (Runtime module namespace reference)
- visual_script_client - **IMPORTS** -> visual_script_client.pve_battle_hud_blocks (Runtime module namespace reference)
- visual_script_client.SoundNotificationsContext - **INHERITS** -> visual_script.context.VScriptContext (Runtime class __bases__)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.setEventPriority (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.playNextQueueEvent (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.getFirstQueueEvent (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.getEventInfoBool (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.getEventInfoString (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.replayLastQueueEvent (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.setCircumstanceGroupWeight (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.getPlayingEventIs2D (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.onAddQueueEvent (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.getCircumstanceInfoBool (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.setEventCooldown (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.getPlayingEventVehicle (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.getEventInfoStringArray (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.clearQueue (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.getPlayingEventPosition (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.getCircumstanceIndex (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.onNotificationBegins (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.getPlayingEventName (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.log (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.getEventInfoFloat (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.getCircumstanceInfoInt (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.getPlayingEventBoundVehicle (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.getCircumstanceInfoString (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.setCircumstanceWeight (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.onPlayQueueEvent (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.destroy (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.getSoundNotifications (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext - **DECLARES_METHOD** -> visual_script_client.SoundNotificationsContext.getEventInfoInt (Runtime class dictionary)
- visual_script_client - **IMPORTS** -> visual_script_client.vehicle_mechanics_common (Runtime module namespace reference)
- visual_script_client - **IMPORTS** -> visual_script_client.bitmask_blocks (Runtime module namespace reference)
- visual_script_client - **IMPORTS** -> visual_script_client.platoon_blocks (Runtime module namespace reference)
- visual_script_client - **IMPORTS** -> visual_script_client.pet_system_blocks (Runtime module namespace reference)
- visual_script_client.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client - **IMPORTS** -> visual_script_client.sound_blocks (Runtime module namespace reference)
- visual_script_client.VehicleContextClient - **INHERITS** -> visual_script.context.VScriptContext (Runtime class __bases__)
- visual_script_client.VehicleContextClient - **DECLARES_METHOD** -> visual_script_client.VehicleContextClient.destroy (Runtime class dictionary)
- visual_script_client.VehicleContextClient - **DECLARES_METHOD** -> visual_script_client.VehicleContextClient.getSelf (Runtime class dictionary)
- visual_script_client - **IMPORTS** -> visual_script_client.battle_hud_block (Runtime module namespace reference)
- visual_script_client - **IMPORTS** -> visual_script_client.arena_blocks (Runtime module namespace reference)
- visual_script_client - **IMPORTS** -> visual_script_client.vehicle_common (Runtime module namespace reference)
- visual_script_client - **IMPORTS** -> visual_script_client.pve_common (Runtime module namespace reference)
- visual_script_client - **IMPORTS** -> visual_script_client.vehicle_blocks (Runtime module namespace reference)
- visual_script_client - **IMPORTS** -> visual_script_client.contexts (Runtime module namespace reference)
- visual_script_client - **IMPORTS** -> visual_script_client.game_settings_blocks (Runtime module namespace reference)
- visual_script_client - **IMPORTS** -> visual_script_client.gameplay_logic_blocks (Runtime module namespace reference)
- visual_script_client - **IMPORTS** -> visual_script_client.event_platform_blocks (Runtime module namespace reference)
- visual_script_client - **IMPORTS** -> visual_script_client.cgf_blocks (Runtime module namespace reference)
- visual_script_client.VSBlockRegistrar - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script_client.VSBlockRegistrar.regTypesFromModule (Runtime class dictionary)
- visual_script_client.VSBlockRegistrar - **DECLARES_PROPERTY** -> visual_script_client.VSBlockRegistrar.aspects (Runtime property descriptor)
- visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script_client.VSBlockRegistrar.regBlocksFromModule (Runtime class dictionary)
- visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script_client.VSBlockRegistrar.getEnums (Runtime class dictionary)
- visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script_client.VSBlockRegistrar.regBlock (Runtime class dictionary)
- visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script_client.VSBlockRegistrar.getStructs (Runtime class dictionary)
- visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script_client.VSBlockRegistrar.getContexts (Runtime class dictionary)
- visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script_client.VSBlockRegistrar.regType (Runtime class dictionary)
- visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script_client.VSBlockRegistrar.getTypes (Runtime class dictionary)
- visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script_client.VSBlockRegistrar.regContext (Runtime class dictionary)
- visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script_client.VSBlockRegistrar.getBlocks (Runtime class dictionary)
- visual_script_client - **IMPORTS** -> visual_script_client.vehicle_mechanics_blocks (Runtime module namespace reference)
- visual_script_client - **EXPOSES_RUNTIME_INSTANCE** -> visual_script.registrar.VSBlockRegistrar (Instance found in module global namespace)
- visual_script_client - **IMPORTS** -> visual_script_client.battle_hints_blocks (Runtime module namespace reference)
- visual_script_client.AbilityContextClient - **INHERITS** -> visual_script_client.contexts.vehicle_context.VehicleContextClient (Runtime class __bases__)
- visual_script_client.AbilityContextClient - **DECLARES_METHOD** -> visual_script_client.AbilityContextClient.setErrorKey (Runtime class dictionary)
- visual_script_client.AbilityContextClient - **DECLARES_METHOD** -> visual_script_client.AbilityContextClient.exhausted (Runtime class dictionary)
- visual_script_client.AbilityContextClient - **DECLARES_METHOD** -> visual_script_client.AbilityContextClient.getEquipmentName (Runtime class dictionary)
- visual_script_client.AbilityContextClient - **DECLARES_METHOD** -> visual_script_client.AbilityContextClient.active (Runtime class dictionary)
- visual_script_client.AbilityContextClient - **DECLARES_METHOD** -> visual_script_client.AbilityContextClient.notrunning (Runtime class dictionary)
- visual_script_client.AbilityContextClient - **DECLARES_METHOD** -> visual_script_client.AbilityContextClient.cooldown (Runtime class dictionary)
- visual_script_client.AbilityContextClient - **DECLARES_METHOD** -> visual_script_client.AbilityContextClient.preparing (Runtime class dictionary)
- visual_script_client.AbilityContextClient - **DECLARES_METHOD** -> visual_script_client.AbilityContextClient.ready (Runtime class dictionary)
- visual_script_client.AbilityContextClient - **DECLARES_METHOD** -> visual_script_client.AbilityContextClient.deploying (Runtime class dictionary)
- visual_script_client.AbilityContextClient - **DECLARES_METHOD** -> visual_script_client.AbilityContextClient.setCanActivate (Runtime class dictionary)
- visual_script_client.AbilityContextClient - **DECLARES_METHOD** -> visual_script_client.AbilityContextClient.unavailable (Runtime class dictionary)
- visual_script_client.AbilityContextClient - **DECLARES_METHOD** -> visual_script_client.AbilityContextClient.startupCooldown (Runtime class dictionary)
- visual_script_client.AbilityContextClient - **DECLARES_METHOD** -> visual_script_client.AbilityContextClient.interrupted (Runtime class dictionary)
- visual_script_client.AbilityContextClient - **DECLARES_METHOD** -> visual_script_client.AbilityContextClient.onSetErrorState (Runtime class dictionary)
- visual_script_client.AbilityContextClient - **DECLARES_METHOD** -> visual_script_client.AbilityContextClient.cleanup (Runtime class dictionary)
- visual_script_client.AbilityContextClient - **DECLARES_METHOD** -> visual_script_client.AbilityContextClient.canActive (Runtime class dictionary)
- visual_script_client - **IMPORTS** -> visual_script_client.scene_blocks (Runtime module namespace reference)
- visual_script_client - **IMPORTS** -> visual_script_client.player_blocks (Runtime module namespace reference)