# gui.impl.lobby.hangar.base.blur

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.hangar.base.blur
- **Objects:** 51
- **Updated:** 2026-12-02 11:12:05

## Objects

### gui.impl.lobby.hangar.base.blur

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/base/blur.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "IBlurController", 
    "IBlurEffect", 
    "IHangarSpace", 
    "ImmediateSceneBlurConfig", 
    "RandomHangarBlur", 
    "absolute_import", 
    "createConfig", 
    "dependency"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.IBlurController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "createBlur", 
    "getSettingsByAlias"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.IBlurController.createBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IBlurController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.IBlurController.getSettingsByAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IBlurController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.base.blur.IBlurEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "config", 
    "disable", 
    "enable", 
    "fini", 
    "updateConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.IBlurEffect.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.blur.IBlurEffect"
}

**Additional Topics:** Visual Effects, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.base.blur.IBlurEffect.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IBlurEffect"
}

**Additional Topics:** Visual Effects, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.IBlurEffect.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IBlurEffect"
}

**Additional Topics:** Visual Effects, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.IBlurEffect.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IBlurEffect"
}

**Additional Topics:** Visual Effects, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.IBlurEffect.updateConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IBlurEffect"
}

**Additional Topics:** Visual Effects, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.base.blur.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, User Interface

### gui.impl.lobby.hangar.base.blur.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.hangar.base.blur.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.blur.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.hangar.base.blur.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.blur.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.blur.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** File System and Packages, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.blur.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.blur.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.blur.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.blur.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Python API and Object Model

### gui.impl.lobby.hangar.base.blur.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.blur.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.ImmediateSceneBlurConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BLUR_CLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.base.blur.ImmediateSceneBlurConfig.BLUR_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.ImmediateSceneBlurConfig"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.base.blur.RandomHangarBlur

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_RandomHangarBlur__blurCtrl", 
    "_RandomHangarBlur__handleSpaceChange", 
    "_RandomHangarBlur__hangarSpace", 
    "destroy", 
    "disable", 
    "enable", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.RandomHangarBlur._RandomHangarBlur__handleSpaceChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.RandomHangarBlur"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.RandomHangarBlur.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.RandomHangarBlur"
}

**Additional Topics:** Damage and Destruction, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.RandomHangarBlur.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.RandomHangarBlur"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.RandomHangarBlur.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.RandomHangarBlur"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.RandomHangarBlur.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.blur.RandomHangarBlur"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.blur.createConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (enabled=False, spaceID=0, settings=, persistent=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

## Relationships

- gui.impl.lobby.hangar.base.blur.IBlurEffect - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.blur.IBlurEffect - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.IBlurEffect.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IBlurEffect - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.IBlurEffect.disable (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IBlurEffect - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.IBlurEffect.enable (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IBlurEffect - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.blur.IBlurEffect.config (Runtime property descriptor)
- gui.impl.lobby.hangar.base.blur.IBlurEffect - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.IBlurEffect.updateConfig (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IBlurController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.base.blur.IBlurController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.IBlurController.createBlur (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IBlurController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.IBlurController.getSettingsByAlias (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.RandomHangarBlur - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.blur.RandomHangarBlur - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.RandomHangarBlur.enable (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.RandomHangarBlur - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.RandomHangarBlur._RandomHangarBlur__handleSpaceChange (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.RandomHangarBlur - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.RandomHangarBlur.init (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.RandomHangarBlur - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.RandomHangarBlur.disable (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.RandomHangarBlur - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.RandomHangarBlur.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.ImmediateSceneBlurConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.blur.ImmediateSceneBlurConfig - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.ImmediateSceneBlurConfig.BLUR_CLS (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.hangar.base.blur.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.blur.IHangarSpace.updateVehicle (Runtime class dictionary)