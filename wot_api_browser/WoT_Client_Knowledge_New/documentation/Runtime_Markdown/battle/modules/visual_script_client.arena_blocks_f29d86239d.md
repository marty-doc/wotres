# visual_script_client.arena_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/visual_script_client.arena_blocks
- **Objects:** 132
- **Updated:** 2026-12-02 11:23:35

## Objects

### visual_script_client.arena_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/visual_script_client/arena_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "ARENA_PERIOD_NAMES", 
    "ASPECT", 
    "ArenaMeta", 
    "ArenaPeriod", 
    "ArenaPeriodStartEvent", 
    "BigWorld", 
    "Block", 
    "ClientArena", 
    "CollideSegment", 
    "CollisionFlags", 
    "GetActiveControlPoints", 
    "GetArenaBorders", 
    "GetControlPoint", 
    "GetControlPointPosition", 
    "GetDataFromStorage", 
    "GetDataFromStorageBase", 
    "GetUDOByName", 
    "GetUDOByNameBase", 
    "GetVehicles", 
    "IS_VS_EDITOR", 
    "InitParam", 
    "List", 
    "Math", 
    "OnBattleRoundFinished", 
    "OnCaptureControlPoint", 
    "SLOT_TYPE", 
    "SetEnvironment", 
    "TEAMS_IN_ARENA", 
    "TunableEventBlock", 
    "absolute_import", 
    "arrayOf", 
    "battle_session", 
    "clientArena", 
    "dependency", 
    "dependencyImporter", 
    "errorVScript", 
    "g_cache", 
    "g_playerEvents", 
    "helpers", 
    "lmap", 
    "weakref"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.ARENA_PERIOD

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.ASPECT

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.ArenaMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.ArenaMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.ArenaMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.ArenaMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.ArenaMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.ArenaMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.ArenaMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.ArenaPeriod

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "PlayerArenaDummy", 
    "_arena", 
    "_execIsStart", 
    "_execTimeFromStart", 
    "_execTimeToEnd", 
    "blockAspects", 
    "blockIcon", 
    "captionText", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.ArenaPeriod.PlayerArenaDummy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriod"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.ArenaPeriod._arena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriod"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.ArenaPeriod._execIsStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriod"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.ArenaPeriod._execTimeFromStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriod"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.ArenaPeriod._execTimeToEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriod"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.ArenaPeriod.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriod"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.ArenaPeriod.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriod"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.ArenaPeriod.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriod"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text

### visual_script_client.arena_blocks.ArenaPeriod.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriod"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.ArenaPeriodStartEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ArenaPeriodStartEvent__onPeriodChange", 
    "_ArenaPeriodStartEvent__subscribe", 
    "_ArenaPeriodStartEvent__unsubscribe", 
    "_arena", 
    "_execTimeToEnd", 
    "blockAspects", 
    "blockIcon", 
    "captionText", 
    "initParams", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### visual_script_client.arena_blocks.ArenaPeriodStartEvent._ArenaPeriodStartEvent__onPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, periodEndTime, periodLength, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriodStartEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### visual_script_client.arena_blocks.ArenaPeriodStartEvent._ArenaPeriodStartEvent__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriodStartEvent"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.ArenaPeriodStartEvent._ArenaPeriodStartEvent__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriodStartEvent"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.ArenaPeriodStartEvent._arena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriodStartEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### visual_script_client.arena_blocks.ArenaPeriodStartEvent._execTimeToEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriodStartEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### visual_script_client.arena_blocks.ArenaPeriodStartEvent.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriodStartEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### visual_script_client.arena_blocks.ArenaPeriodStartEvent.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriodStartEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### visual_script_client.arena_blocks.ArenaPeriodStartEvent.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriodStartEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Localization and Text

### visual_script_client.arena_blocks.ArenaPeriodStartEvent.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriodStartEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### visual_script_client.arena_blocks.ArenaPeriodStartEvent.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriodStartEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### visual_script_client.arena_blocks.ArenaPeriodStartEvent.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriodStartEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### visual_script_client.arena_blocks.Block

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_getInitParams", 
    "_getSlots", 
    "_makeDataInputSlot", 
    "_makeDataOutputSlot", 
    "_makeEventInputSlot", 
    "_makeEventOutputSlot", 
    "_writeLog", 
    "blockId", 
    "captionText", 
    "isOnFinishScriptCallRequired", 
    "isOnStartScriptCallRequired", 
    "onFinishScript", 
    "onStartScript", 
    "planName", 
    "validate", 
    "validateAllRequired"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Controls and Input

### visual_script_client.arena_blocks.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Controls and Input

### visual_script_client.arena_blocks.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### visual_script_client.arena_blocks.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text

### visual_script_client.arena_blocks.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Security and Validation

### visual_script_client.arena_blocks.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Security and Validation

### visual_script_client.arena_blocks.ClientArena

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_execArena", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.ClientArena._execArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.ClientArena.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.CollideSegment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_collide", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.CollideSegment._collide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.CollideSegment"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.CollideSegment.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.CollideSegment"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.CollisionFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "TRIANGLE_BLENDED", 
    "TRIANGLE_CAMERANOCOLLIDE", 
    "TRIANGLE_COLLISIONFLAG_MASK", 
    "TRIANGLE_DOUBLESIDED", 
    "TRIANGLE_MATERIALKIND_MASK", 
    "TRIANGLE_MATERIALKIND_SHIFT", 
    "TRIANGLE_NOCOLLIDE", 
    "TRIANGLE_NOT_IN_BSP", 
    "TRIANGLE_PROJECTILENOCOLLIDE", 
    "TRIANGLE_TERRAIN", 
    "TRIANGLE_TRANSPARENT", 
    "TRIANGLE_WATER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetActiveControlPoints

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "TeamBase", 
    "_CACHE", 
    "_execValue", 
    "blockAspects", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetActiveControlPoints.TeamBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetActiveControlPoints"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetActiveControlPoints._execValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetActiveControlPoints"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetActiveControlPoints.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetActiveControlPoints"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetActiveControlPoints.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetActiveControlPoints"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetArenaBorders

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_arena", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetArenaBorders._arena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.arena_blocks.GetArenaBorders"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetArenaBorders.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetArenaBorders"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetControlPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "TeamBase", 
    "_CACHE", 
    "_execValue", 
    "blockAspects", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetControlPoint.TeamBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetControlPoint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetControlPoint._execValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetControlPoint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetControlPoint.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetControlPoint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetControlPoint.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetControlPoint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetControlPointPosition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DELTA_Y", 
    "_execValue", 
    "blockAspects", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetControlPointPosition._execValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetControlPointPosition"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetControlPointPosition.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetControlPointPosition"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetControlPointPosition.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetControlPointPosition"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetDataFromStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_exec", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.arena_blocks.GetDataFromStorageBase"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetDataFromStorage._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetDataFromStorage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetDataFromStorage.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetDataFromStorage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetDataFromStorageBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_exec", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetDataFromStorageBase._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetDataFromStorageBase"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetDataFromStorageBase.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetDataFromStorageBase"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetUDOByName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_UDOTypes", 
    "_getUDOsOfType", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.arena_blocks.GetUDOByNameBase"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetUDOByName._getUDOsOfType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetUDOByName"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetUDOByName.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetUDOByName"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetUDOByNameBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_UDOTypes", 
    "_allValidUDOs", 
    "_getAll", 
    "_getFirst", 
    "_getUDOsOfType", 
    "blockIcon", 
    "captionText", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetUDOByNameBase._allValidUDOs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetUDOByNameBase"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetUDOByNameBase._getAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetUDOByNameBase"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetUDOByNameBase._getFirst

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetUDOByNameBase"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetUDOByNameBase._getUDOsOfType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetUDOByNameBase"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetUDOByNameBase.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetUDOByNameBase"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetUDOByNameBase.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetUDOByNameBase"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text

### visual_script_client.arena_blocks.GetUDOByNameBase.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetUDOByNameBase"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.GetVehicles

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_execute", 
    "blockAspects", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### visual_script_client.arena_blocks.GetVehicles._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetVehicles"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### visual_script_client.arena_blocks.GetVehicles.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetVehicles"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### visual_script_client.arena_blocks.GetVehicles.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.GetVehicles"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Security and Validation, Vehicles

### visual_script_client.arena_blocks.IS_VS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.InitParam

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.List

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.List"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.OnBattleRoundFinished

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_onRoundFinished", 
    "blockAspects", 
    "blockIcon", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.OnBattleRoundFinished._onRoundFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, winnerTeam, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.OnBattleRoundFinished"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.OnBattleRoundFinished.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.OnBattleRoundFinished"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.OnBattleRoundFinished.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.OnBattleRoundFinished"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.OnBattleRoundFinished.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.OnBattleRoundFinished"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.OnBattleRoundFinished.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.OnBattleRoundFinished"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.OnCaptureControlPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callCompleted", 
    "_callStarted", 
    "_callStopped", 
    "_callUpdated", 
    "_capturingInfoUpdate", 
    "_getInvadersCount", 
    "_getPoints", 
    "_isCurrControlPoint", 
    "_onCaptured", 
    "arena", 
    "blockAspects", 
    "blockIcon", 
    "onFinishScript", 
    "onStartScript", 
    "validate"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.OnCaptureControlPoint._callCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.OnCaptureControlPoint._callStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.OnCaptureControlPoint._callStopped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.OnCaptureControlPoint._callUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.OnCaptureControlPoint._capturingInfoUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, baseID, lastData, currData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.OnCaptureControlPoint._getInvadersCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.OnCaptureControlPoint._getPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.OnCaptureControlPoint._isCurrControlPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseID, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.OnCaptureControlPoint._onCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, baseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.OnCaptureControlPoint.arena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.OnCaptureControlPoint.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.OnCaptureControlPoint.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.OnCaptureControlPoint.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.OnCaptureControlPoint.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.OnCaptureControlPoint.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Security and Validation

### visual_script_client.arena_blocks.SLOT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.SetEnvironment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Maps and Environment

### visual_script_client.arena_blocks.SetEnvironment._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.SetEnvironment"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Maps and Environment

### visual_script_client.arena_blocks.SetEnvironment.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.SetEnvironment"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Maps and Environment

### visual_script_client.arena_blocks.TEAMS_IN_ARENA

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.TunableEventBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_isReady", 
    "_push", 
    "eventProcessor", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### visual_script_client.arena_blocks.TunableEventBlock._isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.TunableEventBlock"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### visual_script_client.arena_blocks.TunableEventBlock._push

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.TunableEventBlock"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### visual_script_client.arena_blocks.TunableEventBlock.eventProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.TunableEventBlock"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.arena_blocks.TunableEventBlock.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.arena_blocks.TunableEventBlock"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Security and Validation

### visual_script_client.arena_blocks.arrayOf

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.dependencyImporter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*modules)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.errorVScript

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (owner, msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.arena_blocks.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### visual_script_client.arena_blocks.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Maps and Environment

## Relationships

- visual_script_client.arena_blocks - **IMPORTS** -> ClientArena (Runtime module namespace reference)
- visual_script_client.arena_blocks.TunableEventBlock - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks.TunableEventBlock - **DECLARES_METHOD** -> visual_script_client.arena_blocks.TunableEventBlock._push (Runtime class dictionary)
- visual_script_client.arena_blocks.TunableEventBlock - **DECLARES_METHOD** -> visual_script_client.arena_blocks.TunableEventBlock.validate (Runtime class dictionary)
- visual_script_client.arena_blocks.TunableEventBlock - **DECLARES_METHOD** -> visual_script_client.arena_blocks.TunableEventBlock._isReady (Runtime class dictionary)
- visual_script_client.arena_blocks.TunableEventBlock - **DECLARES_METHOD** -> visual_script_client.arena_blocks.TunableEventBlock.eventProcessor (Runtime class dictionary)
- visual_script_client.arena_blocks.GetControlPoint - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks.GetControlPoint - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.GetControlPoint - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetControlPoint.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks.GetControlPoint - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetControlPoint.TeamBase (Runtime class dictionary)
- visual_script_client.arena_blocks.GetControlPoint - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetControlPoint._execValue (Runtime class dictionary)
- visual_script_client.arena_blocks.GetControlPoint - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetControlPoint.blockIcon (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint - **INHERITS** -> visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.arena_blocks.OnCaptureControlPoint - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.OnCaptureControlPoint - **DECLARES_METHOD** -> visual_script_client.arena_blocks.OnCaptureControlPoint._getInvadersCount (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint - **DECLARES_METHOD** -> visual_script_client.arena_blocks.OnCaptureControlPoint.onStartScript (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint - **DECLARES_METHOD** -> visual_script_client.arena_blocks.OnCaptureControlPoint._callStarted (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint - **DECLARES_METHOD** -> visual_script_client.arena_blocks.OnCaptureControlPoint.blockIcon (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint - **DECLARES_METHOD** -> visual_script_client.arena_blocks.OnCaptureControlPoint._getPoints (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint - **DECLARES_METHOD** -> visual_script_client.arena_blocks.OnCaptureControlPoint._callUpdated (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint - **DECLARES_METHOD** -> visual_script_client.arena_blocks.OnCaptureControlPoint.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint - **DECLARES_METHOD** -> visual_script_client.arena_blocks.OnCaptureControlPoint.validate (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint - **DECLARES_PROPERTY** -> visual_script_client.arena_blocks.OnCaptureControlPoint.arena (Runtime property descriptor)
- visual_script_client.arena_blocks.OnCaptureControlPoint - **DECLARES_METHOD** -> visual_script_client.arena_blocks.OnCaptureControlPoint._onCaptured (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint - **DECLARES_METHOD** -> visual_script_client.arena_blocks.OnCaptureControlPoint.onFinishScript (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint - **DECLARES_METHOD** -> visual_script_client.arena_blocks.OnCaptureControlPoint._isCurrControlPoint (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint - **DECLARES_METHOD** -> visual_script_client.arena_blocks.OnCaptureControlPoint._callCompleted (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint - **DECLARES_METHOD** -> visual_script_client.arena_blocks.OnCaptureControlPoint._callStopped (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint - **DECLARES_METHOD** -> visual_script_client.arena_blocks.OnCaptureControlPoint._capturingInfoUpdate (Runtime class dictionary)
- visual_script_client.arena_blocks.GetVehicles - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks.GetVehicles - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.GetVehicles - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetVehicles._execute (Runtime class dictionary)
- visual_script_client.arena_blocks.GetVehicles - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetVehicles.validate (Runtime class dictionary)
- visual_script_client.arena_blocks.GetVehicles - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetVehicles.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- visual_script_client.arena_blocks.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- visual_script_client.arena_blocks.List - **DECLARES_METHOD** -> visual_script_client.arena_blocks.List._gorg (Runtime class dictionary)
- visual_script_client.arena_blocks.GetUDOByName - **INHERITS** -> visual_script.arena_blocks.GetUDOByNameBase (Runtime class __bases__)
- visual_script_client.arena_blocks.GetUDOByName - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetUDOByName.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks.GetUDOByName - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetUDOByName._getUDOsOfType (Runtime class dictionary)
- visual_script_client.arena_blocks.GetControlPointPosition - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks.GetControlPointPosition - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.GetControlPointPosition - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetControlPointPosition.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks.GetControlPointPosition - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetControlPointPosition.blockIcon (Runtime class dictionary)
- visual_script_client.arena_blocks.GetControlPointPosition - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetControlPointPosition._execValue (Runtime class dictionary)
- visual_script_client.arena_blocks.CollideSegment - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks.CollideSegment - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.CollideSegment - **DECLARES_METHOD** -> visual_script_client.arena_blocks.CollideSegment.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks.CollideSegment - **DECLARES_METHOD** -> visual_script_client.arena_blocks.CollideSegment._collide (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriod - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks.ArenaPeriod - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.ArenaPeriod - **DECLARES_PROPERTY** -> visual_script_client.arena_blocks.ArenaPeriod._arena (Runtime property descriptor)
- visual_script_client.arena_blocks.ArenaPeriod - **DECLARES_METHOD** -> visual_script_client.arena_blocks.ArenaPeriod._execTimeFromStart (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriod - **DECLARES_METHOD** -> visual_script_client.arena_blocks.ArenaPeriod._execIsStart (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriod - **DECLARES_METHOD** -> visual_script_client.arena_blocks.ArenaPeriod.PlayerArenaDummy (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriod - **DECLARES_METHOD** -> visual_script_client.arena_blocks.ArenaPeriod._execTimeToEnd (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriod - **DECLARES_METHOD** -> visual_script_client.arena_blocks.ArenaPeriod.blockIcon (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriod - **DECLARES_METHOD** -> visual_script_client.arena_blocks.ArenaPeriod.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriod - **DECLARES_METHOD** -> visual_script_client.arena_blocks.ArenaPeriod.captionText (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriod - **DECLARES_METHOD** -> visual_script_client.arena_blocks.ArenaPeriod.initParams (Runtime class dictionary)
- visual_script_client.arena_blocks.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.arena_blocks - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- visual_script_client.arena_blocks - **IMPORTS** -> skeletons.gui.battle_session (Runtime module namespace reference)
- visual_script_client.arena_blocks.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> visual_script_client.arena_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> visual_script_client.arena_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> visual_script_client.arena_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> visual_script_client.arena_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> visual_script_client.arena_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> visual_script_client.arena_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> visual_script_client.arena_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> visual_script_client.arena_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> visual_script_client.arena_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> visual_script_client.arena_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> visual_script_client.arena_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> visual_script_client.arena_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> visual_script_client.arena_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> visual_script_client.arena_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> visual_script_client.arena_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.arena_blocks.Block - **DECLARES_METHOD** -> visual_script_client.arena_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.arena_blocks.ClientArena - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks.ClientArena - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.ClientArena - **DECLARES_METHOD** -> visual_script_client.arena_blocks.ClientArena.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks.ClientArena - **DECLARES_METHOD** -> visual_script_client.arena_blocks.ClientArena._execArena (Runtime class dictionary)
- visual_script_client.arena_blocks.GetDataFromStorage - **INHERITS** -> visual_script.arena_blocks.GetDataFromStorageBase (Runtime class __bases__)
- visual_script_client.arena_blocks.GetDataFromStorage - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetDataFromStorage._exec (Runtime class dictionary)
- visual_script_client.arena_blocks.GetDataFromStorage - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetDataFromStorage.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks.GetDataFromStorageBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks.GetDataFromStorageBase - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.GetDataFromStorageBase - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetDataFromStorageBase._exec (Runtime class dictionary)
- visual_script_client.arena_blocks.GetDataFromStorageBase - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetDataFromStorageBase.initParams (Runtime class dictionary)
- visual_script_client.arena_blocks.CollisionFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.arena_blocks.InitParam - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.arena_blocks.GetArenaBorders - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks.GetArenaBorders - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.GetArenaBorders - **DECLARES_PROPERTY** -> visual_script_client.arena_blocks.GetArenaBorders._arena (Runtime property descriptor)
- visual_script_client.arena_blocks.GetArenaBorders - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetArenaBorders.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks - **IMPORTS** -> Math (Runtime module namespace reference)
- visual_script_client.arena_blocks.ArenaPeriodStartEvent - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks.ArenaPeriodStartEvent - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.ArenaPeriodStartEvent - **DECLARES_PROPERTY** -> visual_script_client.arena_blocks.ArenaPeriodStartEvent._arena (Runtime property descriptor)
- visual_script_client.arena_blocks.ArenaPeriodStartEvent - **DECLARES_METHOD** -> visual_script_client.arena_blocks.ArenaPeriodStartEvent.onFinishScript (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriodStartEvent - **DECLARES_METHOD** -> visual_script_client.arena_blocks.ArenaPeriodStartEvent._ArenaPeriodStartEvent__subscribe (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriodStartEvent - **DECLARES_METHOD** -> visual_script_client.arena_blocks.ArenaPeriodStartEvent._execTimeToEnd (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriodStartEvent - **DECLARES_METHOD** -> visual_script_client.arena_blocks.ArenaPeriodStartEvent.blockIcon (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriodStartEvent - **DECLARES_METHOD** -> visual_script_client.arena_blocks.ArenaPeriodStartEvent.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriodStartEvent - **DECLARES_METHOD** -> visual_script_client.arena_blocks.ArenaPeriodStartEvent._ArenaPeriodStartEvent__onPeriodChange (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriodStartEvent - **DECLARES_METHOD** -> visual_script_client.arena_blocks.ArenaPeriodStartEvent.onStartScript (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriodStartEvent - **DECLARES_METHOD** -> visual_script_client.arena_blocks.ArenaPeriodStartEvent.captionText (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriodStartEvent - **DECLARES_METHOD** -> visual_script_client.arena_blocks.ArenaPeriodStartEvent.initParams (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriodStartEvent - **DECLARES_METHOD** -> visual_script_client.arena_blocks.ArenaPeriodStartEvent._ArenaPeriodStartEvent__unsubscribe (Runtime class dictionary)
- visual_script_client.arena_blocks - **IMPORTS** -> weakref (Runtime module namespace reference)
- visual_script_client.arena_blocks - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- visual_script_client.arena_blocks.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.arena_blocks.GetUDOByNameBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks.GetUDOByNameBase - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.GetUDOByNameBase - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetUDOByNameBase._getAll (Runtime class dictionary)
- visual_script_client.arena_blocks.GetUDOByNameBase - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetUDOByNameBase.blockIcon (Runtime class dictionary)
- visual_script_client.arena_blocks.GetUDOByNameBase - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetUDOByNameBase._allValidUDOs (Runtime class dictionary)
- visual_script_client.arena_blocks.GetUDOByNameBase - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetUDOByNameBase._getFirst (Runtime class dictionary)
- visual_script_client.arena_blocks.GetUDOByNameBase - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetUDOByNameBase.captionText (Runtime class dictionary)
- visual_script_client.arena_blocks.GetUDOByNameBase - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetUDOByNameBase.initParams (Runtime class dictionary)
- visual_script_client.arena_blocks.GetUDOByNameBase - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetUDOByNameBase._getUDOsOfType (Runtime class dictionary)
- visual_script_client.arena_blocks - **IMPORTS** -> helpers (Runtime module namespace reference)
- visual_script_client.arena_blocks.SetEnvironment - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks.SetEnvironment - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.SetEnvironment - **DECLARES_METHOD** -> visual_script_client.arena_blocks.SetEnvironment.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks.SetEnvironment - **DECLARES_METHOD** -> visual_script_client.arena_blocks.SetEnvironment._execute (Runtime class dictionary)
- visual_script_client.arena_blocks.OnBattleRoundFinished - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks.OnBattleRoundFinished - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.OnBattleRoundFinished - **DECLARES_METHOD** -> visual_script_client.arena_blocks.OnBattleRoundFinished.onStartScript (Runtime class dictionary)
- visual_script_client.arena_blocks.OnBattleRoundFinished - **DECLARES_METHOD** -> visual_script_client.arena_blocks.OnBattleRoundFinished.onFinishScript (Runtime class dictionary)
- visual_script_client.arena_blocks.OnBattleRoundFinished - **DECLARES_METHOD** -> visual_script_client.arena_blocks.OnBattleRoundFinished._onRoundFinished (Runtime class dictionary)
- visual_script_client.arena_blocks.OnBattleRoundFinished - **DECLARES_METHOD** -> visual_script_client.arena_blocks.OnBattleRoundFinished.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks.OnBattleRoundFinished - **DECLARES_METHOD** -> visual_script_client.arena_blocks.OnBattleRoundFinished.blockIcon (Runtime class dictionary)
- visual_script_client.arena_blocks - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- visual_script_client.arena_blocks.GetActiveControlPoints - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks.GetActiveControlPoints - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.GetActiveControlPoints - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetActiveControlPoints.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks.GetActiveControlPoints - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetActiveControlPoints.TeamBase (Runtime class dictionary)
- visual_script_client.arena_blocks.GetActiveControlPoints - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetActiveControlPoints._execValue (Runtime class dictionary)
- visual_script_client.arena_blocks.GetActiveControlPoints - **DECLARES_METHOD** -> visual_script_client.arena_blocks.GetActiveControlPoints.blockIcon (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.arena_blocks.ArenaMeta - **DECLARES_METHOD** -> visual_script_client.arena_blocks.ArenaMeta.blockCategory (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaMeta - **DECLARES_METHOD** -> visual_script_client.arena_blocks.ArenaMeta.blockColor (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaMeta - **DECLARES_METHOD** -> visual_script_client.arena_blocks.ArenaMeta.blockIcon (Runtime class dictionary)