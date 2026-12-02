# visual_script_client.camera_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Camera and View
- **Identifier:** REPL://module/visual_script_client.camera_blocks
- **Objects:** 57
- **Updated:** 2026-12-02 11:23:36

## Objects

### visual_script_client.camera_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/visual_script_client/camera_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ASPECT", 
    "ActivateCameraWithOverlay", 
    "Block", 
    "CGF", 
    "CameraMeta", 
    "DeactivateCameraWithOverlay", 
    "GetCamera", 
    "GetCameraName", 
    "InputHandler", 
    "Keys", 
    "Meta", 
    "OnCameraSwitched", 
    "SLOT_TYPE", 
    "SwitchCamera", 
    "absolute_import", 
    "cameras", 
    "dependency", 
    "dependencyImporter", 
    "game_control", 
    "hangar_camera_manager", 
    "lock_overlays", 
    "utils"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.ASPECT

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

### visual_script_client.camera_blocks.ActivateCameraWithOverlay

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_execute", 
    "_handleKeyEvent", 
    "blockAspects", 
    "onFinishScript", 
    "onStartScript", 
    "overlay"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.camera_blocks.CameraMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.ActivateCameraWithOverlay._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.ActivateCameraWithOverlay"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.ActivateCameraWithOverlay._handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.ActivateCameraWithOverlay"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Controls and Input

### visual_script_client.camera_blocks.ActivateCameraWithOverlay.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.ActivateCameraWithOverlay"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.ActivateCameraWithOverlay.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.ActivateCameraWithOverlay"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.ActivateCameraWithOverlay.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.ActivateCameraWithOverlay"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.Block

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

### visual_script_client.camera_blocks.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Controls and Input

### visual_script_client.camera_blocks.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Controls and Input

### visual_script_client.camera_blocks.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### visual_script_client.camera_blocks.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text

### visual_script_client.camera_blocks.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Security and Validation

### visual_script_client.camera_blocks.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Security and Validation

### visual_script_client.camera_blocks.CameraMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.CameraMeta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.CameraMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.CameraMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.CameraMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.CameraMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.CameraMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.CameraMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.CameraMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.DeactivateCameraWithOverlay

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_execute", 
    "blockAspects", 
    "overlay"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.camera_blocks.CameraMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.DeactivateCameraWithOverlay._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.DeactivateCameraWithOverlay"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.DeactivateCameraWithOverlay.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.DeactivateCameraWithOverlay"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.GetCamera

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDirection", 
    "_getPosition", 
    "hangarSpace"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.camera_blocks.CameraMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.GetCamera._getDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.GetCamera"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.GetCamera._getPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.GetCamera"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.GetCameraName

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
    "visual_script_client.camera_blocks.CameraMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.GetCameraName._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.GetCameraName"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.GetCameraName.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.GetCameraName"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.Meta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon", 
    "blockModule", 
    "blockName", 
    "initParams", 
    "mode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.Meta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.Meta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.Meta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.Meta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.Meta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.Meta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.Meta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.Meta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.Meta.blockModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.Meta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.Meta.blockName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.Meta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.Meta.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.Meta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.Meta.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.Meta"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.OnCameraSwitched

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "_onCameraSwitched", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.camera_blocks.CameraMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.OnCameraSwitched._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.OnCameraSwitched"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.OnCameraSwitched._onCameraSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.OnCameraSwitched"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.OnCameraSwitched.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.OnCameraSwitched"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.SLOT_TYPE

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

### visual_script_client.camera_blocks.SwitchCamera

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
    "visual_script_client.camera_blocks.CameraMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.SwitchCamera._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.SwitchCamera"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.SwitchCamera.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.camera_blocks.SwitchCamera"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.camera_blocks.dependencyImporter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*modules)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

## Relationships

- visual_script_client.camera_blocks.ActivateCameraWithOverlay - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.camera_blocks.ActivateCameraWithOverlay - **INHERITS** -> visual_script_client.camera_blocks.CameraMeta (Runtime class __bases__)
- visual_script_client.camera_blocks.ActivateCameraWithOverlay - **DECLARES_METHOD** -> visual_script_client.camera_blocks.ActivateCameraWithOverlay._execute (Runtime class dictionary)
- visual_script_client.camera_blocks.ActivateCameraWithOverlay - **DECLARES_METHOD** -> visual_script_client.camera_blocks.ActivateCameraWithOverlay.onFinishScript (Runtime class dictionary)
- visual_script_client.camera_blocks.ActivateCameraWithOverlay - **DECLARES_METHOD** -> visual_script_client.camera_blocks.ActivateCameraWithOverlay.blockAspects (Runtime class dictionary)
- visual_script_client.camera_blocks.ActivateCameraWithOverlay - **DECLARES_METHOD** -> visual_script_client.camera_blocks.ActivateCameraWithOverlay._handleKeyEvent (Runtime class dictionary)
- visual_script_client.camera_blocks.ActivateCameraWithOverlay - **DECLARES_METHOD** -> visual_script_client.camera_blocks.ActivateCameraWithOverlay.onStartScript (Runtime class dictionary)
- visual_script_client.camera_blocks - **IMPORTS** -> cgf_components.hangar_camera_manager (Runtime module namespace reference)
- visual_script_client.camera_blocks.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.camera_blocks.GetCamera - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.camera_blocks.GetCamera - **INHERITS** -> visual_script_client.camera_blocks.CameraMeta (Runtime class __bases__)
- visual_script_client.camera_blocks.GetCamera - **DECLARES_METHOD** -> visual_script_client.camera_blocks.GetCamera._getDirection (Runtime class dictionary)
- visual_script_client.camera_blocks.GetCamera - **DECLARES_METHOD** -> visual_script_client.camera_blocks.GetCamera._getPosition (Runtime class dictionary)
- visual_script_client.camera_blocks - **IMPORTS** -> gui.shared.lock_overlays (Runtime module namespace reference)
- visual_script_client.camera_blocks.OnCameraSwitched - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.camera_blocks.OnCameraSwitched - **INHERITS** -> visual_script_client.camera_blocks.CameraMeta (Runtime class __bases__)
- visual_script_client.camera_blocks.OnCameraSwitched - **DECLARES_METHOD** -> visual_script_client.camera_blocks.OnCameraSwitched.blockAspects (Runtime class dictionary)
- visual_script_client.camera_blocks.OnCameraSwitched - **DECLARES_METHOD** -> visual_script_client.camera_blocks.OnCameraSwitched._onCameraSwitched (Runtime class dictionary)
- visual_script_client.camera_blocks.OnCameraSwitched - **DECLARES_METHOD** -> visual_script_client.camera_blocks.OnCameraSwitched._initialize (Runtime class dictionary)
- visual_script_client.camera_blocks - **IMPORTS** -> gui.InputHandler (Runtime module namespace reference)
- visual_script_client.camera_blocks.GetCameraName - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.camera_blocks.GetCameraName - **INHERITS** -> visual_script_client.camera_blocks.CameraMeta (Runtime class __bases__)
- visual_script_client.camera_blocks.GetCameraName - **DECLARES_METHOD** -> visual_script_client.camera_blocks.GetCameraName._execute (Runtime class dictionary)
- visual_script_client.camera_blocks.GetCameraName - **DECLARES_METHOD** -> visual_script_client.camera_blocks.GetCameraName.blockAspects (Runtime class dictionary)
- visual_script_client.camera_blocks - **IMPORTS** -> skeletons.gui.shared.utils (Runtime module namespace reference)
- visual_script_client.camera_blocks - **IMPORTS** -> skeletons.gui.game_control (Runtime module namespace reference)
- visual_script_client.camera_blocks.SwitchCamera - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.camera_blocks.SwitchCamera - **INHERITS** -> visual_script_client.camera_blocks.CameraMeta (Runtime class __bases__)
- visual_script_client.camera_blocks.SwitchCamera - **DECLARES_METHOD** -> visual_script_client.camera_blocks.SwitchCamera._execute (Runtime class dictionary)
- visual_script_client.camera_blocks.SwitchCamera - **DECLARES_METHOD** -> visual_script_client.camera_blocks.SwitchCamera.blockAspects (Runtime class dictionary)
- visual_script_client.camera_blocks - **IMPORTS** -> Keys (Runtime module namespace reference)
- visual_script_client.camera_blocks - **IMPORTS** -> AvatarInputHandler.cameras (Runtime module namespace reference)
- visual_script_client.camera_blocks.CameraMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.camera_blocks.CameraMeta - **DECLARES_METHOD** -> visual_script_client.camera_blocks.CameraMeta.blockCategory (Runtime class dictionary)
- visual_script_client.camera_blocks.CameraMeta - **DECLARES_METHOD** -> visual_script_client.camera_blocks.CameraMeta.blockColor (Runtime class dictionary)
- visual_script_client.camera_blocks.CameraMeta - **DECLARES_METHOD** -> visual_script_client.camera_blocks.CameraMeta.blockAspects (Runtime class dictionary)
- visual_script_client.camera_blocks.CameraMeta - **DECLARES_METHOD** -> visual_script_client.camera_blocks.CameraMeta.blockIcon (Runtime class dictionary)
- visual_script_client.camera_blocks.DeactivateCameraWithOverlay - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.camera_blocks.DeactivateCameraWithOverlay - **INHERITS** -> visual_script_client.camera_blocks.CameraMeta (Runtime class __bases__)
- visual_script_client.camera_blocks.DeactivateCameraWithOverlay - **DECLARES_METHOD** -> visual_script_client.camera_blocks.DeactivateCameraWithOverlay._execute (Runtime class dictionary)
- visual_script_client.camera_blocks.DeactivateCameraWithOverlay - **DECLARES_METHOD** -> visual_script_client.camera_blocks.DeactivateCameraWithOverlay.blockAspects (Runtime class dictionary)
- visual_script_client.camera_blocks - **IMPORTS** -> CGF (Runtime module namespace reference)
- visual_script_client.camera_blocks - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- visual_script_client.camera_blocks.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.camera_blocks.Meta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.camera_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.camera_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script_client.camera_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.camera_blocks.Meta.blockName (Runtime class dictionary)
- visual_script_client.camera_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.camera_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script_client.camera_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.camera_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script_client.camera_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.camera_blocks.Meta.mode (Runtime class dictionary)
- visual_script_client.camera_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.camera_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script_client.camera_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.camera_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script_client.camera_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.camera_blocks.Meta.initParams (Runtime class dictionary)
- visual_script_client.camera_blocks.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.camera_blocks.Block - **DECLARES_METHOD** -> visual_script_client.camera_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.camera_blocks.Block - **DECLARES_METHOD** -> visual_script_client.camera_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.camera_blocks.Block - **DECLARES_METHOD** -> visual_script_client.camera_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.camera_blocks.Block - **DECLARES_METHOD** -> visual_script_client.camera_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.camera_blocks.Block - **DECLARES_METHOD** -> visual_script_client.camera_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.camera_blocks.Block - **DECLARES_METHOD** -> visual_script_client.camera_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.camera_blocks.Block - **DECLARES_METHOD** -> visual_script_client.camera_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.camera_blocks.Block - **DECLARES_METHOD** -> visual_script_client.camera_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.camera_blocks.Block - **DECLARES_METHOD** -> visual_script_client.camera_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.camera_blocks.Block - **DECLARES_METHOD** -> visual_script_client.camera_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.camera_blocks.Block - **DECLARES_METHOD** -> visual_script_client.camera_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.camera_blocks.Block - **DECLARES_METHOD** -> visual_script_client.camera_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.camera_blocks.Block - **DECLARES_METHOD** -> visual_script_client.camera_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.camera_blocks.Block - **DECLARES_METHOD** -> visual_script_client.camera_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.camera_blocks.Block - **DECLARES_METHOD** -> visual_script_client.camera_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.camera_blocks.Block - **DECLARES_METHOD** -> visual_script_client.camera_blocks.Block.captionText (Runtime class dictionary)