# gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model
- **Objects:** 204
- **Updated:** 2026-12-02 11:09:02

## Objects

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/main_view_model.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AnimationState", 
    "Array", 
    "Enum", 
    "MainScreenState", 
    "MainViewModel", 
    "MissionsStateModel", 
    "NewOperationBanner", 
    "OperationModel", 
    "OperationStatusModel", 
    "SelectOperationModel", 
    "VehicleInfoModel", 
    "ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.AnimationState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ANIMATION_STARTED", 
    "ASSEMBLING", 
    "CONTINUE_BACK", 
    "CONTINUE_CLAIM_DETAIL", 
    "CONTINUE_DETAIL_INFO", 
    "IDLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.AnimationState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.AnimationState"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "addArray", 
    "addBool", 
    "addMap", 
    "addNumber", 
    "addReal", 
    "addResource", 
    "addString", 
    "addViewModel", 
    "clear", 
    "getValue", 
    "invalidate", 
    "remove", 
    "removeValues", 
    "reserve", 
    "setArray", 
    "setBool", 
    "setMap", 
    "setNumber", 
    "setReal", 
    "setResource", 
    "setString", 
    "setViewModel", 
    "slots", 
    "transaction"
  ], 
  "bases": [
    "typing.Iterable"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Security and Validation

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.removeValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.reserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, capacity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Store and Purchases

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Enum"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Enum"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainScreenState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ASSEMBLING", 
    "MISSIONS", 
    "PROGRESSION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainScreenState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainScreenState"
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "ANIMATION_STATE", 
    "DETAIL_ID", 
    "OPERATION_ID", 
    "_initialize", 
    "banner", 
    "getActiveOperationId", 
    "getAnimationState", 
    "getBannerType", 
    "getCameraFlightInProgress", 
    "getCampaignName", 
    "getMainScreenState", 
    "getMenuItems", 
    "getMenuItemsType", 
    "getMissionsModelType", 
    "getOperations", 
    "getOperationsType", 
    "getStatusType", 
    "getVehicleType", 
    "missionsModel", 
    "onAdditionalMission", 
    "onBack", 
    "onClaimDetail", 
    "onDetailInfo", 
    "onMission", 
    "onMouseOver3dScene", 
    "onMoveSpace", 
    "onOperationStatusButtonClick", 
    "onSwitchOperation", 
    "onVehiclePreview", 
    "setActiveOperationId", 
    "setAnimationState", 
    "setCameraFlightInProgress", 
    "setCampaignName", 
    "setFreeCamera", 
    "setMainScreenState", 
    "setMenuItems", 
    "setOperations", 
    "showDetailVideo", 
    "showOperationVehicleVideo", 
    "showStylePreview", 
    "showVehicleInHangar", 
    "status", 
    "updateAnimationState", 
    "vehicle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.banner

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getActiveOperationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getAnimationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getBannerType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getCameraFlightInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getCampaignName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getMainScreenState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getMenuItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getMenuItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getMissionsModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getOperations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getOperationsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getStatusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.missionsModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setActiveOperationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setAnimationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setCameraFlightInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setCampaignName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setMainScreenState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setMenuItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setOperations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "changeCategory", 
    "getAllMissions", 
    "getAllMissionsType", 
    "getMissionsCategory", 
    "setAllMissions", 
    "setMissionsCategory"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel.getAllMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel.getAllMissionsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel.getMissionsCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel.setAllMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel.setMissionsCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getBannerState", 
    "getEnabled", 
    "getFirstTimeEntrance", 
    "getOperationId", 
    "setBannerState", 
    "setEnabled", 
    "setFirstTimeEntrance", 
    "setOperationId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.getBannerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.getEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.getFirstTimeEntrance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.getOperationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.setBannerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.setFirstTimeEntrance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.setOperationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_initialize", 
    "getAdditionalMissions", 
    "getAdditionalMissionsType", 
    "getDeltaFrom", 
    "getDetails", 
    "getDetailsType", 
    "getMaxValue", 
    "getMissions", 
    "getMissionsType", 
    "getOperationId", 
    "getOperationState", 
    "getRewards", 
    "getRewardsType", 
    "getValue", 
    "getVehicleInHangar", 
    "setAdditionalMissions", 
    "setDeltaFrom", 
    "setDetails", 
    "setMaxValue", 
    "setMissions", 
    "setOperationId", 
    "setOperationState", 
    "setRewards", 
    "setValue", 
    "setVehicleInHangar"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getAdditionalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getAdditionalMissionsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getDeltaFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getDetailsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getMaxValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getMissionsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getOperationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getVehicleInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setAdditionalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setDeltaFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setMaxValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setOperationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setVehicleInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getCurrentOperationId", 
    "getCurrentOperationName", 
    "getNextOperationName", 
    "getOperationIdToPerform", 
    "getRequiredVehicleLevel", 
    "getStatus", 
    "setCurrentOperationId", 
    "setCurrentOperationName", 
    "setNextOperationName", 
    "setOperationIdToPerform", 
    "setRequiredVehicleLevel", 
    "setStatus"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.getCurrentOperationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.getCurrentOperationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.getNextOperationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.getOperationIdToPerform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.getRequiredVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.setCurrentOperationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.setCurrentOperationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.setNextOperationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.setOperationIdToPerform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.setRequiredVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.setStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getActive", 
    "getCompleted", 
    "getOperationIcon", 
    "getOperationId", 
    "getOperationName", 
    "getState", 
    "setActive", 
    "setCompleted", 
    "setOperationIcon", 
    "setOperationId", 
    "setOperationName", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.getActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.getCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.getOperationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.getOperationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.getOperationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.setActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.setCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.setOperationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.setOperationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.setOperationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "_initialize", 
    "getFromWotPlus", 
    "getInventoryId", 
    "getIsElite", 
    "getIsPremium", 
    "getRentLeftBattles", 
    "getRentLeftTime", 
    "getRentLeftWins", 
    "getState", 
    "getTags", 
    "getVehicleId", 
    "getVehicleLongName", 
    "getVehicleLvl", 
    "getVehicleName", 
    "getVehicleNation", 
    "getVehicleRole", 
    "getVehicleShortName", 
    "getVehicleType", 
    "setFromWotPlus", 
    "setInventoryId", 
    "setIsElite", 
    "setIsPremium", 
    "setRentLeftBattles", 
    "setRentLeftTime", 
    "setRentLeftWins", 
    "setState", 
    "setTags", 
    "setVehicleId", 
    "setVehicleLongName", 
    "setVehicleLvl", 
    "setVehicleName", 
    "setVehicleNation", 
    "setVehicleRole", 
    "setVehicleShortName", 
    "setVehicleType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getFromWotPlus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getInventoryId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getIsPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getRentLeftBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getRentLeftTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getRentLeftWins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleLongName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleShortName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setFromWotPlus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setInventoryId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setIsPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setRentLeftBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setRentLeftTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setRentLeftWins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleLongName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleShortName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addArrayProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addBoolProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addMapProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addNumberProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, propertyType, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addPropertyAsPyObjectEntity

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addRealProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addResourceProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addStringProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addViewModelProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addViewProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, pyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel.commit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel.hold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Store and Purchases

## Relationships

- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleNation (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setFromWotPlus (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setRentLeftBattles (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getRentLeftTime (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getIsPremium (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleShortName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleLongName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setTags (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setRentLeftTime (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getInventoryId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setRentLeftWins (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleLongName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getRentLeftBattles (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleNation (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleRole (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleShortName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleLvl (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleRole (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getTags (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setIsPremium (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setVehicleLvl (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getFromWotPlus (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getRentLeftWins (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getIsElite (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setIsElite (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.setInventoryId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.VehicleInfoModel.getVehicleId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel.getMissionsCategory (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel.getAllMissionsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel.setAllMissions (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel.getAllMissions (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MissionsStateModel.setMissionsCategory (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setView (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel.rollback (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getView (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel.hold (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel.transaction (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._setValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._getReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.ViewModel.commit (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.getNextOperationName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.getCurrentOperationName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.setRequiredVehicleLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.getOperationIdToPerform (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.setOperationIdToPerform (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.setNextOperationName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.getStatus (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.setCurrentOperationId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.setStatus (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.setCurrentOperationName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.getRequiredVehicleLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationStatusModel.getCurrentOperationId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainScreenState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainScreenState - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainScreenState._member_type_ (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel - **DECLARES_PROPERTY** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.status (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getCampaignName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getOperationsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getMainScreenState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getBannerType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setActiveOperationId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getActiveOperationId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getMenuItemsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setCampaignName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getCameraFlightInProgress (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel - **DECLARES_PROPERTY** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.banner (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getStatusType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel - **DECLARES_PROPERTY** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.missionsModel (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setCameraFlightInProgress (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getMissionsModelType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setOperations (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getOperations (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setMainScreenState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setMenuItems (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.setAnimationState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getMenuItems (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel - **DECLARES_PROPERTY** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.vehicle (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getAnimationState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.MainViewModel.getVehicleType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setMissions (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setAdditionalMissions (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getMissions (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setOperationState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getOperationState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setMaxValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setDetails (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setDeltaFrom (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setOperationId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getDetailsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getRewards (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getDetails (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getDeltaFrom (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getOperationId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getVehicleInHangar (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setRewards (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getMissionsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.setVehicleInHangar (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getAdditionalMissionsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getMaxValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getAdditionalMissions (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.OperationModel.getRewardsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.setEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.setFirstTimeEntrance (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.setBannerState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.getBannerState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.getEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.getFirstTimeEntrance (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.setOperationId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.NewOperationBanner.getOperationId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.getOperationName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.getState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.setOperationId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.getCompleted (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.setState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.getOperationIcon (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.setCompleted (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.getActive (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.setOperationName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.setActive (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.setOperationIcon (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.SelectOperationModel.getOperationId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Enum - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Enum._member_type_ (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Enum - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Enum._convert (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array - **INHERITS** -> typing.Iterable (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.invalidate (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.addNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.transaction (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.removeValues (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.clear (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.remove (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.getValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array._gorg (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.setArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.Array.reserve (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.AnimationState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.AnimationState - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_model.AnimationState._member_type_ (Runtime class dictionary)