# holiday_ops.visual_script_client.ho_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/holiday_ops.visual_script_client.ho_blocks
- **Objects:** 198
- **Updated:** 2026-12-02 11:19:54

## Objects

### holiday_ops.visual_script_client.ho_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 90, 
  "attribute_names": [
    "ASPECT", 
    "Block", 
    "CGF", 
    "ClientUpdateManager", 
    "CreateCollider", 
    "CurrentVehicle", 
    "EDITOR_TYPE", 
    "FadeIn", 
    "FadeOut", 
    "GenericComponents", 
    "GetAnimatorState", 
    "GetCurrentObject", 
    "GetDogTokenReceived", 
    "GetEnvironmentState", 
    "GetNavigation", 
    "GetSackOwnerTokenReceived", 
    "GetSlotInfo", 
    "GiftMachineButtonPress", 
    "HandleKeyEvent", 
    "HidePreviewUI", 
    "InputHandler", 
    "IsChallengeMainQuestsCompleted", 
    "IsChallengeUpdated", 
    "IsEventSuspended", 
    "IsFriendHangar", 
    "IsGuestQuestsCompletedFully", 
    "IsPreviewVehicleOrStyleSelected", 
    "IsTokenReceived", 
    "Meta", 
    "NYSwitchCamera", 
    "NavigateTo", 
    "NewYearMeta", 
    "NyCoinsCount", 
    "OnBoughtToy", 
    "OnCelebQuestReroll", 
    "OnChallengeUpdated", 
    "OnCloseCelebrityStories", 
    "OnCustomizationObjectLevelUp", 
    "OnDogTokenReceived", 
    "OnEnvironmentStateUpdated", 
    "OnEventStateUpdate", 
    "OnExitPreview", 
    "OnFriendHangarSwitched", 
    "OnGiftMachineRedButtonPressStateChange", 
    "OnGuestDoAction", 
    "OnGuestTokenReceived", 
    "OnHangToy", 
    "OnMegaTokenReceived", 
    "OnNavigation", 
    "OnNyCoinsCountChange", 
    "OnPreviewVehicleOrStyleSelected", 
    "OnResourcesUpdate", 
    "OnRewardAnimationChange", 
    "OnSackOwnerTokenReceived", 
    "OnVehicleChanged", 
    "Physics", 
    "SLOT_TYPE", 
    "SendObjectHoverEvent", 
    "ShowCelebrityStory", 
    "ShowPreviewUI", 
    "ShowSimpleTooltip", 
    "SwitchEnvironmentState", 
    "_MEGA_DECORATION_TOKEN_BY_CAMERANAME", 
    "absolute_import", 
    "app_loader", 
    "camera_blocks", 
    "celebrity_quests_helpers", 
    "commonConstants", 
    "dependency", 
    "dependencyImporter", 
    "event_dispatcher", 
    "events", 
    "gameControlSkeletons", 
    "game_control", 
    "guiConstants", 
    "guiShared", 
    "guiSharedUtils", 
    "hangar_camera_manager", 
    "hoGuiShared", 
    "ho_loggers", 
    "navigation", 
    "settings_constants", 
    "wg_async", 
    "wulf"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.ASPECT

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

### holiday_ops.visual_script_client.ho_blocks.Block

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

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### holiday_ops.visual_script_client.ho_blocks.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### holiday_ops.visual_script_client.ho_blocks.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.visual_script_client.ho_blocks.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### holiday_ops.visual_script_client.ho_blocks.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### holiday_ops.visual_script_client.ho_blocks.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### holiday_ops.visual_script_client.ho_blocks.CreateCollider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.CreateCollider._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.CreateCollider"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.EDITOR_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "COMPLEX_KEY_SELECTOR", 
    "ENUM_SELECTOR", 
    "NONE", 
    "STR_KEY_SELECTOR", 
    "VEHICLE_NAME_SELECTOR", 
    "VEHICLE_PRESET_SELECTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.FadeIn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_FadeIn__fadeManager", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.FadeIn._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.FadeIn"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.FadeOut

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_FadeOut__fadeManager", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.FadeOut._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.FadeOut"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.GetAnimatorState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Animation, Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.GetAnimatorState._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.GetAnimatorState"
}

**Additional Topics:** Animation, Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.GetCurrentObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.GetCurrentObject._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.GetCurrentObject"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.GetDogTokenReceived

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_GetDogTokenReceived__hoController", 
    "_exec"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.GetDogTokenReceived._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.GetDogTokenReceived"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.GetEnvironmentState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_GetEnvironmentState__hoController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### holiday_ops.visual_script_client.ho_blocks.GetEnvironmentState._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.GetEnvironmentState"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### holiday_ops.visual_script_client.ho_blocks.GetNavigation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.GetNavigation._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.GetNavigation"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.GetSackOwnerTokenReceived

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_GetSackOwnerTokenReceived__hoController", 
    "_exec"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.GetSackOwnerTokenReceived._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.GetSackOwnerTokenReceived"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.GetSlotInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_GetSlotInfo__hoController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.GetSlotInfo._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.GetSlotInfo"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.GiftMachineButtonPress

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_GiftMachineButtonPress__giftMachineCtrl", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.GiftMachineButtonPress._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.GiftMachineButtonPress"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_handleKeyEvent", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent._handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### holiday_ops.visual_script_client.ho_blocks.HidePreviewUI

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.visual_script_client.ho_blocks.HidePreviewUI._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.HidePreviewUI"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.visual_script_client.ho_blocks.IsChallengeMainQuestsCompleted

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_IsChallengeMainQuestsCompleted__celebritySceneController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.visual_script_client.ho_blocks.IsChallengeMainQuestsCompleted._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.IsChallengeMainQuestsCompleted"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.visual_script_client.ho_blocks.IsChallengeUpdated

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_IsChallengeUpdated__celebritySceneController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.IsChallengeUpdated._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.IsChallengeUpdated"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.IsEventSuspended

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_IsEventSuspended__hoController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.visual_script_client.ho_blocks.IsEventSuspended._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.IsEventSuspended"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.visual_script_client.ho_blocks.IsFriendHangar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_IsFriendHangar__friendsService", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.visual_script_client.ho_blocks.IsFriendHangar._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.IsFriendHangar"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.visual_script_client.ho_blocks.IsGuestQuestsCompletedFully

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_IsGuestQuestsCompletedFully__celebrityController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.visual_script_client.ho_blocks.IsGuestQuestsCompletedFully._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.IsGuestQuestsCompletedFully"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.visual_script_client.ho_blocks.IsPreviewVehicleOrStyleSelected

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### holiday_ops.visual_script_client.ho_blocks.IsPreviewVehicleOrStyleSelected._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.IsPreviewVehicleOrStyleSelected"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### holiday_ops.visual_script_client.ho_blocks.IsTokenReceived

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_IsTokenReceived__hoController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.IsTokenReceived._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.IsTokenReceived"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.Meta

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

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.Meta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.Meta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.Meta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.Meta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.Meta.blockModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.Meta.blockName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.Meta.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.Meta.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Meta"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.NYSwitchCamera

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta", 
    "visual_script_client.camera_blocks.SwitchCamera"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.NYSwitchCamera._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.NYSwitchCamera"
}

**Additional Topics:** Camera and View, Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.NavigateTo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_NavigateTo__friendsService", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.NavigateTo._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.NavigateTo"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.NewYearMeta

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

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.NewYearMeta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.NewYearMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.NewYearMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.NewYearMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.NyCoinsCount

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_NyCoinsCount__hoController", 
    "_exec"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.NyCoinsCount._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.NyCoinsCount"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnBoughtToy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_OnBoughtToy__hoController", 
    "_execute", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnBoughtToy._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnBoughtToy"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnBoughtToy.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnBoughtToy"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnBoughtToy.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnBoughtToy"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_OnCelebQuestReroll__celebrityController", 
    "_execute", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_OnChallengeUpdated__celebritySceneController", 
    "_onQuestsUpdated", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated._onQuestsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_execute", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_OnCustomizationObjectLevelUp__hoController", 
    "_execute", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_OnDogTokenReceived__friendsService", 
    "_OnDogTokenReceived__hoController", 
    "_OnDogTokenReceived__onTokensUpdate", 
    "_exec", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived._OnDogTokenReceived__onTokensUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_OnEnvironmentStateUpdated__hoController", 
    "_execute", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_OnEventStateUpdate__hoController", 
    "_exec", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.visual_script_client.ho_blocks.OnExitPreview

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_execute", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.visual_script_client.ho_blocks.OnExitPreview._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnExitPreview"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.visual_script_client.ho_blocks.OnExitPreview.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnExitPreview"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.visual_script_client.ho_blocks.OnExitPreview.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnExitPreview"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_OnFriendHangarSwitched__friendsService", 
    "_execute", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_OnGiftMachineRedButtonPressStateChange__giftMachineCtrl", 
    "_OnGiftMachineRedButtonPressStateChange__onRedButtonStateChanged", 
    "_exec", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange._OnGiftMachineRedButtonPressStateChange__onRedButtonStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_OnGuestDoAction__celebrityController", 
    "_exec", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestName, actionType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_OnGuestTokenReceived__celebrityController", 
    "_OnGuestTokenReceived__friendsService", 
    "_OnGuestTokenReceived__hoController", 
    "_exec", 
    "_handleTokenUpdate", 
    "_initialize", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived._handleTokenUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnHangToy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_OnHangToy__hoController", 
    "_execute", 
    "_executeList", 
    "onFinishScript", 
    "onStartScript", 
    "subscribeUpdateSlots", 
    "unsubscribeUpdateSlots"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnHangToy._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID, toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnHangToy"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnHangToy._executeList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotsInfoList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnHangToy"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnHangToy.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnHangToy"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnHangToy.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnHangToy"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnHangToy.subscribeUpdateSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnHangToy"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.visual_script_client.ho_blocks.OnHangToy.unsubscribeUpdateSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnHangToy"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_OnMegaTokenReceived__execForToken", 
    "_OnMegaTokenReceived__finalizeGlade", 
    "_OnMegaTokenReceived__friendsService", 
    "_OnMegaTokenReceived__hangarSpace", 
    "_OnMegaTokenReceived__hoController", 
    "_OnMegaTokenReceived__onTokensUpdate", 
    "_init", 
    "_onCameraSwitched", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived._OnMegaTokenReceived__execForToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived._OnMegaTokenReceived__finalizeGlade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived._OnMegaTokenReceived__onTokensUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived._init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived._onCameraSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived"
}

**Additional Topics:** Camera and View, Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnNavigation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_onObjectStateChanged", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnNavigation._onObjectStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnNavigation"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnNavigation.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnNavigation"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnNavigation.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnNavigation"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_OnNyCoinsCountChange__hoController", 
    "_OnNyCoinsCountChange__onHOCoinsUpdate", 
    "_exec", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange._OnNyCoinsCountChange__onHOCoinsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_OnPreviewVehicleOrStyleSelected__onPreviewVehicleSelected", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected._OnPreviewVehicleOrStyleSelected__onPreviewVehicleSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_OnResourcesUpdate__hoController", 
    "_handleUpdate", 
    "_initialize", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate._handleUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_OnRewardAnimationChange__giftMachineCtrl", 
    "_OnRewardAnimationChange__onSkipAnimStateChanged", 
    "_exec", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Animation, Equipment and Consumables, Progression and Economy

### holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange._OnRewardAnimationChange__onSkipAnimStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange"
}

**Additional Topics:** Animation, Equipment and Consumables, Progression and Economy

### holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange"
}

**Additional Topics:** Animation, Equipment and Consumables, Progression and Economy

### holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange"
}

**Additional Topics:** Animation, Equipment and Consumables, Progression and Economy

### holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange"
}

**Additional Topics:** Animation, Equipment and Consumables, Progression and Economy

### holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_OnSackOwnerTokenReceived__friendsService", 
    "_OnSackOwnerTokenReceived__hoController", 
    "_OnSackOwnerTokenReceived__onTokensUpdate", 
    "_exec", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived._OnSackOwnerTokenReceived__onTokensUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_OnVehicleChanged__hangarSpace", 
    "_OnVehicleChanged__onVehicleChanged", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged._OnVehicleChanged__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.visual_script_client.ho_blocks.SLOT_TYPE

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

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.SendObjectHoverEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "HOVER_IN", 
    "HOVER_OUT", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.visual_script_client.ho_blocks.SendObjectHoverEvent._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.SendObjectHoverEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.visual_script_client.ho_blocks.ShowCelebrityStory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.ShowCelebrityStory._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.ShowCelebrityStory"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.ShowPreviewUI

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.visual_script_client.ho_blocks.ShowPreviewUI._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.ShowPreviewUI"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.visual_script_client.ho_blocks.ShowSimpleTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ShowSimpleTooltip__appLoader", 
    "_onHideSimpleTooltip", 
    "_onShowSimpleTooltip"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.ShowSimpleTooltip._onHideSimpleTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.ShowSimpleTooltip"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.ShowSimpleTooltip._onShowSimpleTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.ShowSimpleTooltip"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ho_blocks.SwitchEnvironmentState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_SwitchEnvironmentState__hoController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### holiday_ops.visual_script_client.ho_blocks.SwitchEnvironmentState._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.SwitchEnvironmentState"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### holiday_ops.visual_script_client.ho_blocks.dependencyImporter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*modules)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- holiday_ops.visual_script_client.ho_blocks.NavigateTo - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.NavigateTo - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.NavigateTo - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.NavigateTo._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange._exec (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange._OnRewardAnimationChange__onSkipAnimStateChanged (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.HidePreviewUI - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.HidePreviewUI - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.HidePreviewUI - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.HidePreviewUI._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived._OnSackOwnerTokenReceived__onTokensUpdate (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived._exec (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.NyCoinsCount - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.NyCoinsCount - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.NyCoinsCount - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.NyCoinsCount._exec (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.GetNavigation - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetNavigation - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetNavigation - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.GetNavigation._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate._handleUpdate (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate._initialize (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks - **IMPORTS** -> holiday_ops_common.ho_constants (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks.IsPreviewVehicleOrStyleSelected - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsPreviewVehicleOrStyleSelected - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsPreviewVehicleOrStyleSelected - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.IsPreviewVehicleOrStyleSelected._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.IsFriendHangar - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsFriendHangar - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsFriendHangar - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.IsFriendHangar._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks - **IMPORTS** -> cgf_components.hangar_camera_manager (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks.ShowCelebrityStory - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.ShowCelebrityStory - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.ShowCelebrityStory - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.ShowCelebrityStory._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated._onQuestsUpdated (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks - **IMPORTS** -> skeletons.gui.app_loader (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks - **IMPORTS** -> holiday_ops.gui.shared.event_dispatcher (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks - **IMPORTS** -> gui.InputHandler (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks - **IMPORTS** -> CGF (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks.SwitchEnvironmentState - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.SwitchEnvironmentState - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.SwitchEnvironmentState - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.SwitchEnvironmentState._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.EDITOR_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived._handleTokenUpdate (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived._initialize (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived._exec (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks - **IMPORTS** -> account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks.SendObjectHoverEvent - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.SendObjectHoverEvent - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.SendObjectHoverEvent - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.SendObjectHoverEvent._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived._OnMegaTokenReceived__finalizeGlade (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived._OnMegaTokenReceived__onTokensUpdate (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived._OnMegaTokenReceived__execForToken (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived._onCameraSwitched (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived._init (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks - **IMPORTS** -> holiday_ops.skeletons.game_control (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks.OnBoughtToy - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnBoughtToy - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnBoughtToy - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnBoughtToy.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnBoughtToy - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnBoughtToy._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnBoughtToy - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnBoughtToy.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.IsChallengeUpdated - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsChallengeUpdated - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsChallengeUpdated - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.IsChallengeUpdated._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks.GetEnvironmentState - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetEnvironmentState - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetEnvironmentState - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.GetEnvironmentState._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks - **IMPORTS** -> skeletons.gui.shared.utils (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks.IsGuestQuestsCompletedFully - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsGuestQuestsCompletedFully - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsGuestQuestsCompletedFully - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.IsGuestQuestsCompletedFully._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate._exec (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.IsTokenReceived - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsTokenReceived - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsTokenReceived - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.IsTokenReceived._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.GiftMachineButtonPress - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GiftMachineButtonPress - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GiftMachineButtonPress - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.GiftMachineButtonPress._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks - **IMPORTS** -> frameworks.wulf (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks - **IMPORTS** -> wg_async (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks.NYSwitchCamera - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.NYSwitchCamera - **INHERITS** -> visual_script_client.camera_blocks.SwitchCamera (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.NYSwitchCamera - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.NYSwitchCamera._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnNavigation - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnNavigation - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnNavigation - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnNavigation._onObjectStateChanged (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnNavigation - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnNavigation.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnNavigation - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnNavigation.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange._OnNyCoinsCountChange__onHOCoinsUpdate (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange._exec (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks - **IMPORTS** -> holiday_ops.gui.ho_constants (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks.GetCurrentObject - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetCurrentObject - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetCurrentObject - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.GetCurrentObject._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange._OnGiftMachineRedButtonPressStateChange__onRedButtonStateChanged (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange._exec (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks - **IMPORTS** -> holiday_ops.gui.shared (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnExitPreview - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnExitPreview - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnExitPreview - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnExitPreview.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnExitPreview - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnExitPreview._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnExitPreview - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnExitPreview.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks - **IMPORTS** -> holiday_ops.ui_logging.loggers (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks - **IMPORTS** -> gui.ClientUpdateManager (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks.GetSlotInfo - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetSlotInfo - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetSlotInfo - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.GetSlotInfo._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.CreateCollider - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.CreateCollider - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.CreateCollider - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.CreateCollider._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks - **IMPORTS** -> visual_script_client.camera_blocks (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks.IsEventSuspended - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsEventSuspended - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsEventSuspended - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.IsEventSuspended._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.ShowSimpleTooltip - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.ShowSimpleTooltip - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.ShowSimpleTooltip - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.ShowSimpleTooltip._onHideSimpleTooltip (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.ShowSimpleTooltip - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.ShowSimpleTooltip._onShowSimpleTooltip (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent._handleKeyEvent (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks - **IMPORTS** -> holiday_ops.helpers.celebrity_quests_helpers (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks.GetSackOwnerTokenReceived - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetSackOwnerTokenReceived - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetSackOwnerTokenReceived - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.GetSackOwnerTokenReceived._exec (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks - **IMPORTS** -> Physics (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.Block._getInitParams (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.Block.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.Block.blockId (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.Block.validateAllRequired (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.Block.validate (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.Block._writeLog (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.Block.planName (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.Block._getSlots (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.Block.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.Block.captionText (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks - **IMPORTS** -> gui.shared (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected._OnPreviewVehicleOrStyleSelected__onPreviewVehicleSelected (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnHangToy - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnHangToy - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnHangToy - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnHangToy._executeList (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnHangToy - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnHangToy.unsubscribeUpdateSlots (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnHangToy - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnHangToy._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnHangToy - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnHangToy.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnHangToy - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnHangToy.subscribeUpdateSlots (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnHangToy - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnHangToy.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.GetAnimatorState - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetAnimatorState - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetAnimatorState - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.GetAnimatorState._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.ShowPreviewUI - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.ShowPreviewUI - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.ShowPreviewUI - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.ShowPreviewUI._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.GetDogTokenReceived - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetDogTokenReceived - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetDogTokenReceived - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.GetDogTokenReceived._exec (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction._exec (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.FadeOut - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.FadeOut - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.FadeOut - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.FadeOut._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged._OnVehicleChanged__onVehicleChanged (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks - **IMPORTS** -> holiday_ops.gui.shared.events (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks.NewYearMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.NewYearMeta - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta.blockCategory (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.NewYearMeta - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta.blockColor (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.NewYearMeta - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta.blockAspects (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.NewYearMeta - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta.blockIcon (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.Meta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.Meta - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.Meta.blockCategory (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Meta - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.Meta.blockName (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Meta - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.Meta.blockIcon (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Meta - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.Meta.blockAspects (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Meta - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.Meta.mode (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Meta - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.Meta.blockColor (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Meta - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.Meta.blockModule (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Meta - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.Meta.initParams (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.IsChallengeMainQuestsCompleted - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsChallengeMainQuestsCompleted - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsChallengeMainQuestsCompleted - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.IsChallengeMainQuestsCompleted._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks - **IMPORTS** -> skeletons.gui.game_control (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived._OnDogTokenReceived__onTokensUpdate (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived._exec (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks - **IMPORTS** -> CurrentVehicle (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks - **IMPORTS** -> holiday_ops.helpers.navigation (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks.FadeIn - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.FadeIn - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.FadeIn - **DECLARES_METHOD** -> holiday_ops.visual_script_client.ho_blocks.FadeIn._execute (Runtime class dictionary)