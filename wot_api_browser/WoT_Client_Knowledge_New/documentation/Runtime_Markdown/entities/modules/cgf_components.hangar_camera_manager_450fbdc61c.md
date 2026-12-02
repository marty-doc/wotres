# cgf_components.hangar_camera_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components.hangar_camera_manager
- **Objects:** 225
- **Updated:** 2026-12-02 10:57:54

## Objects

### cgf_components.hangar_camera_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/hangar_camera_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ActiveCameraComponent", 
    "BigWorld", 
    "CGF", 
    "CameraComponent", 
    "CameraFlightComponent", 
    "CameraMode", 
    "CameraRelatedEvents", 
    "DOFParams", 
    "DofComponent", 
    "Event", 
    "FlyByComponent", 
    "FovComponent", 
    "FovExtended", 
    "HangarCameraFlyby", 
    "HangarCameraIdle", 
    "HangarCameraParallax", 
    "HangarCameraSystem", 
    "HangarCameraYawFilter", 
    "IHangarSpace", 
    "IS_CLIENT", 
    "ISettingsCore", 
    "IdleComponent", 
    "Math", 
    "OrbitComponent", 
    "ParallaxComponent", 
    "ShiftComponent", 
    "TANK_CAMERA_NAMES", 
    "VehicleToCameraAlignmentComponent", 
    "WeakMethodProxy", 
    "_DEFAULT_MOTION_BLUR_", 
    "_DOFParams", 
    "_DOF_START_PROGRESS_", 
    "_DURATION_", 
    "_EASE_SQUARE_OUT", 
    "_FlightParams", 
    "_MouseMoveParams", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "division", 
    "first", 
    "g_eventBus", 
    "isAlmostEqual", 
    "logging", 
    "math", 
    "math_utils", 
    "namedtuple", 
    "partial", 
    "typing"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ActiveCameraComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.CameraComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "fluency", 
    "name", 
    "rotationSensitivity", 
    "zoomSensitivity"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.CameraComponent.fluency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.CameraComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.CameraComponent.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.CameraComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.CameraComponent.rotationSensitivity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.CameraComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.CameraComponent.zoomSensitivity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.CameraComponent"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, User Interface

### cgf_components.hangar_camera_manager.CameraFlightComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "cameraName", 
    "duration", 
    "easing", 
    "motionBlur", 
    "points"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.CameraFlightComponent.cameraName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.CameraFlightComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.CameraFlightComponent.duration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.CameraFlightComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.CameraFlightComponent.easing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.CameraFlightComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.CameraFlightComponent.motionBlur

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.CameraFlightComponent"
}

**Additional Topics:** Animation, Camera and View, Equipment and Consumables, User Interface

### cgf_components.hangar_camera_manager.CameraFlightComponent.points

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.CameraFlightComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.CameraMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "PLATOON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Equipment and Consumables, User Interface

### cgf_components.hangar_camera_manager.CameraRelatedEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CAMERA_ENTITY_UPDATED", 
    "FORCE_DISABLE_CAMERA_MOVEMENT", 
    "FORCE_DISABLE_IDLE_PARALAX_MOVEMENT", 
    "IDLE_CAMERA", 
    "LOBBY_VIEW_MOUSE_MOVE", 
    "ON_RESIZE", 
    "VEHICLE_LOADING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.hangar_camera_manager.DOFParams

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

DOFParams(nearStart, nearDist, farStart, farDist)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "farDist", 
    "farStart", 
    "nearDist", 
    "nearStart"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.DOFParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.DOFParams"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.DOFParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new DOFParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.DOFParams"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.DOFParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new DOFParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.DOFParams"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.DOFParams.farDist

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.DOFParams"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.DOFParams.farStart

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.DOFParams"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.DOFParams.nearDist

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.DOFParams"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.DOFParams.nearStart

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.DOFParams"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.DofComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "farDist", 
    "farStart", 
    "nearDist", 
    "nearStart"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.DofComponent.farDist

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.DofComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.DofComponent.farStart

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.DofComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.DofComponent.nearDist

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.DofComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.DofComponent.nearStart

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.DofComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.FlyByComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "category", 
    "distance", 
    "domain", 
    "duration", 
    "editorTitle", 
    "pitch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.FovComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.FovComponent.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.FovComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.FovExtended

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_FovExtended__getActualDefaultVerticalFov", 
    "_FovExtended__instance", 
    "_FovExtended__setEnabled", 
    "_FovExtended__setHorizontalFov", 
    "actualDefaultVerticalFov", 
    "arNormal", 
    "arWide", 
    "calculateVerticalFov", 
    "clampFov", 
    "enabled", 
    "getFovAbsoluteValue", 
    "horizontalFov", 
    "instance", 
    "refreshFov", 
    "resetFov", 
    "setFovByAbsoluteValue", 
    "setFovByMultiplier"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.FovExtended._FovExtended__getActualDefaultVerticalFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.FovExtended._FovExtended__setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.FovExtended._FovExtended__setHorizontalFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.FovExtended.actualDefaultVerticalFov

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.FovExtended.calculateVerticalFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (horizontalFovValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.FovExtended.clampFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (fov)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.FovExtended.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.FovExtended.getFovAbsoluteValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.FovExtended.horizontalFov

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.FovExtended.instance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.FovExtended.refreshFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.FovExtended.resetFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.FovExtended.setFovByAbsoluteValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.FovExtended.setFovByMultiplier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraFlyby

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_HangarCameraFlyby__callback", 
    "_HangarCameraFlyby__callbackDelayer", 
    "_HangarCameraFlyby__camera", 
    "_HangarCameraFlyby__distEasing", 
    "_HangarCameraFlyby__findFlybyComponent", 
    "_HangarCameraFlyby__hangarSpace", 
    "_HangarCameraFlyby__isActive", 
    "_HangarCameraFlyby__pitchEasing", 
    "_HangarCameraFlyby__timeDeltaMeter", 
    "_HangarCameraFlyby__timeFromStart", 
    "_HangarCameraFlyby__update", 
    "_HangarCameraFlyby__yawEasing", 
    "activate", 
    "deactivate", 
    "fini", 
    "isActive"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraFlyby._HangarCameraFlyby__findFlybyComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraFlyby"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraFlyby._HangarCameraFlyby__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraFlyby"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraFlyby.activate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraFlyby"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraFlyby.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraFlyby"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraFlyby.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraFlyby"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraFlyby.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraFlyby"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraIdle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "IdleParams", 
    "MAX_DT", 
    "TIME_OUT", 
    "_HangarCameraIdle__easeOutValue", 
    "_HangarCameraIdle__getHangarCamPeriodSetting", 
    "_HangarCameraIdle__onCameraForceDisable", 
    "_HangarCameraIdle__setCameraParams", 
    "_HangarCameraIdle__setStartParams", 
    "_HangarCameraIdle__sinValue", 
    "_HangarCameraIdle__startCameraIdle", 
    "_HangarCameraIdle__stopCameraIdle", 
    "_HangarCameraIdle__updateEasingOut", 
    "_HangarCameraIdle__updateIdleMovement", 
    "_HangarCameraIdle__updateValue", 
    "_onHangarCamPeriodChanged", 
    "activate", 
    "deactivate", 
    "destroy", 
    "initialize", 
    "isActive", 
    "setStartDelay"
  ], 
  "bases": [
    "gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener", 
    "helpers.CallbackDelayer.CallbackDelayer", 
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraIdle.IdleParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__easeOutValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startSpeed, prevValue, dt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__getHangarCamPeriodSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__onCameraForceDisable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__setCameraParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, yaw, pitch, dist)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__setStartParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__sinValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__startCameraIdle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__stopCameraIdle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__updateEasingOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__updateIdleMovement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__updateValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraIdle._onHangarCamPeriodChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraIdle.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraIdle.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraIdle.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle"
}

**Additional Topics:** Camera and View, Damage and Destruction, Equipment and Consumables, User Interface

### cgf_components.hangar_camera_manager.HangarCameraIdle.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, easingInTime, pitchParams, distParams, yawPeriod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraIdle.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraIdle.setStartDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delay)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraParallax

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CURSOR_POSITION_CLAMP_VALUE", 
    "MAX_DT", 
    "_HangarCameraParallax__checkToSkipUpdate", 
    "_HangarCameraParallax__getClampedCursor", 
    "_HangarCameraParallax__handleIdleCameraActivation", 
    "_HangarCameraParallax__handleKeyEvent", 
    "_HangarCameraParallax__onForceDisable", 
    "_HangarCameraParallax__onSettingsChanged", 
    "_HangarCameraParallax__update", 
    "activate", 
    "deactivate", 
    "destroy", 
    "initialize", 
    "isActive", 
    "onWindowAccessibilityChanged", 
    "setEnabled", 
    "settingsCore"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer", 
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__checkToSkipUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__getClampedCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__handleIdleCameraActivation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__onForceDisable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraParallax.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraParallax.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraParallax.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax"
}

**Additional Topics:** Camera and View, Damage and Destruction, Equipment and Consumables, User Interface

### cgf_components.hangar_camera_manager.HangarCameraParallax.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, distanceDelta, angelsDelta, smoothing)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraParallax.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraParallax.onWindowAccessibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAccessible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax"
}

**Additional Topics:** User Interface, Camera and View, Equipment and Consumables, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraParallax.setEnabled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 62, 
  "attribute_names": [
    "ActiveCameraAccess", 
    "ActiveCameraIterate", 
    "CameraAccess", 
    "CameraActivated", 
    "CameraFlightAccess", 
    "CameraIterate", 
    "DofAccess", 
    "FlyByAccess", 
    "FovAccess", 
    "IdleAccess", 
    "OrbitAccess", 
    "OrbitActivated", 
    "OrbitIterate", 
    "ParallaxAccess", 
    "Reactions", 
    "ShiftAccess", 
    "TransformAccess", 
    "VehicleToCameraAlignmentAccess", 
    "_HangarCameraSystem__activateDOF", 
    "_HangarCameraSystem__calculateDynamicFov", 
    "_HangarCameraSystem__deactivateCameraComponents", 
    "_HangarCameraSystem__handleLobbyViewMouseEvent", 
    "_HangarCameraSystem__interpolateDOF", 
    "_HangarCameraSystem__interpolateFOV", 
    "_HangarCameraSystem__normaliseAngle", 
    "_HangarCameraSystem__onCameraSwitched", 
    "_HangarCameraSystem__onFlybyFinished", 
    "_HangarCameraSystem__onSetFovSetting", 
    "_HangarCameraSystem__setCameraShift", 
    "_HangarCameraSystem__setupCamera", 
    "_HangarCameraSystem__setupFlightParams", 
    "_HangarCameraSystem__startFlight", 
    "_HangarCameraSystem__switchByCameraName", 
    "_hangarSpace", 
    "_settingsCore", 
    "activateCamera", 
    "activateCameraFlyby", 
    "cameraExists", 
    "deactivateCameraFlyby", 
    "enableMovementByMouse", 
    "enablePlatoonMode", 
    "findCameraGameObjectByName", 
    "getCameraFlyBy", 
    "getCurrentCameraName", 
    "isCameraAdded", 
    "isCameraSwitching", 
    "moveCamera", 
    "onCameraAdded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onOrbitCameraActivated", 
    "resetCameraTarget", 
    "setDOFParams", 
    "setMinDist", 
    "switchByCameraName", 
    "switchToTank", 
    "tick", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__activateDOF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** User Interface, Camera and View, Equipment and Consumables, Events and Handlers

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__interpolateDOF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__interpolateFOV

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__normaliseAngle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, angle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__onCameraSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__onFlybyFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__onSetFovSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__setCameraShift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shiftComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__setupCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__setupFlightParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, prevCameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__startFlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevMatrix, targetMatrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__switchByCameraName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem.activateCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem.activateCameraFlyby

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem.cameraExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem.deactivateCameraFlyby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem.enableMovementByMouse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem.enablePlatoonMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Equipment and Consumables, User Interface

### cgf_components.hangar_camera_manager.HangarCameraSystem.findCameraGameObjectByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem.getCameraFlyBy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem.getCurrentCameraName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem.isCameraAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem.isCameraSwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem.moveCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem.onCameraAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem.onOrbitCameraActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem.resetCameraTarget

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem.setDOFParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem.setMinDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem.switchByCameraName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem.switchToTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraYawFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_HangarCameraYawFilter__normalize", 
    "_HangarCameraYawFilter__refresh", 
    "getNextYaw", 
    "toLimit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraYawFilter._HangarCameraYawFilter__normalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, angle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraYawFilter"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraYawFilter._HangarCameraYawFilter__refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, angle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraYawFilter"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraYawFilter.getNextYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentYaw, targetYaw, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraYawFilter"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.HangarCameraYawFilter.toLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inAngle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraYawFilter"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IHangarSpace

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

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Camera and View, Damage and Destruction, Equipment and Consumables, User Interface

### cgf_components.hangar_camera_manager.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

### cgf_components.hangar_camera_manager.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

### cgf_components.hangar_camera_manager.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Equipment and Consumables, User Interface

### cgf_components.hangar_camera_manager.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Camera and View, Equipment and Consumables, User Interface

### cgf_components.hangar_camera_manager.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, File System and Packages, User Interface

### cgf_components.hangar_camera_manager.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** User Interface, Camera and View, Equipment and Consumables, Hangar and Garage

### cgf_components.hangar_camera_manager.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Vehicles, Camera and View, Equipment and Consumables, User Interface

### cgf_components.hangar_camera_manager.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Camera and View, Detection and Visibility, Equipment and Consumables, User Interface

### cgf_components.hangar_camera_manager.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, User Interface

### cgf_components.hangar_camera_manager.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** User Interface, Camera and View, Equipment and Consumables, Hangar and Garage

### cgf_components.hangar_camera_manager.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, User Interface

### cgf_components.hangar_camera_manager.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IdleComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "distLimits", 
    "distPeriod", 
    "easingInTime", 
    "pitchLimits", 
    "pitchPeriod", 
    "yawPeriod"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IdleComponent.distLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IdleComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IdleComponent.distPeriod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IdleComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IdleComponent.easingInTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IdleComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IdleComponent.pitchLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IdleComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IdleComponent.pitchPeriod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IdleComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.IdleComponent.yawPeriod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IdleComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.OrbitComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "currentDist", 
    "currentPitch", 
    "currentYaw", 
    "distLimits", 
    "pitchLimits", 
    "yawLimits"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.OrbitComponent.currentDist

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.OrbitComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.OrbitComponent.currentPitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.OrbitComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.OrbitComponent.currentYaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.OrbitComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.OrbitComponent.distLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.OrbitComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.OrbitComponent.pitchLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.OrbitComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.OrbitComponent.yawLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.OrbitComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ParallaxComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "angelsDelta", 
    "distanceDelta", 
    "smoothing"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ParallaxComponent.angelsDelta

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.ParallaxComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ParallaxComponent.distanceDelta

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.ParallaxComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ParallaxComponent.smoothing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.ParallaxComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ShiftComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "pivotHalfTimeMultiplier", 
    "shiftPivotDistances", 
    "shiftPivotLows"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ShiftComponent.pivotHalfTimeMultiplier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.ShiftComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ShiftComponent.shiftPivotDistances

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.ShiftComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.ShiftComponent.shiftPivotLows

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.ShiftComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.VehicleToCameraAlignmentComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "serialName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.WeakMethodProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager._DEFAULT_MOTION_BLUR_

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.12

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Animation, Camera and View, Equipment and Consumables, User Interface

### cgf_components.hangar_camera_manager._DOFParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "active", 
    "farDist", 
    "farStart", 
    "nearDist", 
    "nearStart"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager._DOF_START_PROGRESS_

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager._DURATION_

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager._EASE_SQUARE_OUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager._FlightParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "duration", 
    "easing", 
    "motionBlur", 
    "route"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager._MouseMoveParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "distConstraints", 
    "distLength", 
    "pitchConstraints", 
    "rotationSensitivity", 
    "setPivotShifts", 
    "shiftPivotDistances", 
    "shiftPivotLows", 
    "updateLength", 
    "yawConstraints", 
    "zoomSensitivity"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager._MouseMoveParams.setPivotShifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shiftPivotLows, shiftPivotDistances)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager._MouseMoveParams"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager._MouseMoveParams.updateLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.hangar_camera_manager._MouseMoveParams"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager._logger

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

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.isAlmostEqual

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.hangar_camera_manager.partial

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

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

## Relationships

- cgf_components.hangar_camera_manager.DOFParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- cgf_components.hangar_camera_manager.DOFParams - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.DOFParams._make (Runtime class dictionary)
- cgf_components.hangar_camera_manager.DOFParams - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.DOFParams.farStart (Runtime property descriptor)
- cgf_components.hangar_camera_manager.DOFParams - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.DOFParams.farDist (Runtime property descriptor)
- cgf_components.hangar_camera_manager.DOFParams - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.DOFParams._replace (Runtime class dictionary)
- cgf_components.hangar_camera_manager.DOFParams - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.DOFParams._asdict (Runtime class dictionary)
- cgf_components.hangar_camera_manager.DOFParams - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.DOFParams.nearStart (Runtime property descriptor)
- cgf_components.hangar_camera_manager.DOFParams - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.DOFParams.nearDist (Runtime property descriptor)
- cgf_components.hangar_camera_manager.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.hangar_camera_manager.FovExtended - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.hangar_camera_manager.FovExtended - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.FovExtended.resetFov (Runtime class dictionary)
- cgf_components.hangar_camera_manager.FovExtended - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.FovExtended.setFovByMultiplier (Runtime class dictionary)
- cgf_components.hangar_camera_manager.FovExtended - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.FovExtended._FovExtended__setHorizontalFov (Runtime class dictionary)
- cgf_components.hangar_camera_manager.FovExtended - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.FovExtended._FovExtended__getActualDefaultVerticalFov (Runtime class dictionary)
- cgf_components.hangar_camera_manager.FovExtended - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.FovExtended.actualDefaultVerticalFov (Runtime property descriptor)
- cgf_components.hangar_camera_manager.FovExtended - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.FovExtended.clampFov (Runtime class dictionary)
- cgf_components.hangar_camera_manager.FovExtended - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.FovExtended.horizontalFov (Runtime property descriptor)
- cgf_components.hangar_camera_manager.FovExtended - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.FovExtended.setFovByAbsoluteValue (Runtime class dictionary)
- cgf_components.hangar_camera_manager.FovExtended - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.FovExtended.enabled (Runtime property descriptor)
- cgf_components.hangar_camera_manager.FovExtended - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.FovExtended.instance (Runtime class dictionary)
- cgf_components.hangar_camera_manager.FovExtended - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.FovExtended.refreshFov (Runtime class dictionary)
- cgf_components.hangar_camera_manager.FovExtended - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.FovExtended._FovExtended__setEnabled (Runtime class dictionary)
- cgf_components.hangar_camera_manager.FovExtended - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.FovExtended.calculateVerticalFov (Runtime class dictionary)
- cgf_components.hangar_camera_manager.FovExtended - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.FovExtended.getFovAbsoluteValue (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IdleComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.hangar_camera_manager.IdleComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.IdleComponent.distPeriod (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IdleComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.IdleComponent.pitchPeriod (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IdleComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.IdleComponent.easingInTime (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IdleComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.IdleComponent.distLimits (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IdleComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.IdleComponent.yawPeriod (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IdleComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.IdleComponent.pitchLimits (Runtime property descriptor)
- cgf_components.hangar_camera_manager.FlyByComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.hangar_camera_manager - **IMPORTS** -> math_utils (Runtime module namespace reference)
- cgf_components.hangar_camera_manager.ActiveCameraComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.hangar_camera_manager - **IMPORTS** -> Math (Runtime module namespace reference)
- cgf_components.hangar_camera_manager.OrbitComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.hangar_camera_manager.OrbitComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.OrbitComponent.currentYaw (Runtime property descriptor)
- cgf_components.hangar_camera_manager.OrbitComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.OrbitComponent.currentPitch (Runtime property descriptor)
- cgf_components.hangar_camera_manager.OrbitComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.OrbitComponent.currentDist (Runtime property descriptor)
- cgf_components.hangar_camera_manager.OrbitComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.OrbitComponent.distLimits (Runtime property descriptor)
- cgf_components.hangar_camera_manager.OrbitComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.OrbitComponent.yawLimits (Runtime property descriptor)
- cgf_components.hangar_camera_manager.OrbitComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.OrbitComponent.pitchLimits (Runtime property descriptor)
- cgf_components.hangar_camera_manager.HangarCameraFlyby - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.hangar_camera_manager.HangarCameraFlyby - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraFlyby.activate (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraFlyby - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraFlyby.deactivate (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraFlyby - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraFlyby._HangarCameraFlyby__update (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraFlyby - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraFlyby._HangarCameraFlyby__findFlybyComponent (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraFlyby - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraFlyby.fini (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraFlyby - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.HangarCameraFlyby.isActive (Runtime property descriptor)
- cgf_components.hangar_camera_manager.ParallaxComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.hangar_camera_manager.ParallaxComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.ParallaxComponent.angelsDelta (Runtime property descriptor)
- cgf_components.hangar_camera_manager.ParallaxComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.ParallaxComponent.distanceDelta (Runtime property descriptor)
- cgf_components.hangar_camera_manager.ParallaxComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.ParallaxComponent.smoothing (Runtime property descriptor)
- cgf_components.hangar_camera_manager - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.hangar_camera_manager - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- cgf_components.hangar_camera_manager.HangarCameraIdle - **INHERITS** -> gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener (Runtime class __bases__)
- cgf_components.hangar_camera_manager.HangarCameraIdle - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- cgf_components.hangar_camera_manager.HangarCameraIdle - **INHERITS** -> helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- cgf_components.hangar_camera_manager.HangarCameraIdle - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraIdle.activate (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__updateValue (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__startCameraIdle (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__updateEasingOut (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraIdle.initialize (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraIdle.destroy (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__setCameraParams (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraIdle.IdleParams (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__updateIdleMovement (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__stopCameraIdle (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraIdle.deactivate (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__sinValue (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraIdle._onHangarCamPeriodChanged (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__setStartParams (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__getHangarCamPeriodSetting (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraIdle.setStartDelay (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraIdle.isActive (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__easeOutValue (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__onCameraForceDisable (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.IHangarSpace.getAnchorParams (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.IHangarSpace.isModelLoaded (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.IHangarSpace.removeVehicle (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.IHangarSpace.visibilityMask (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.IHangarSpace.space (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.IHangarSpace.init (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.IHangarSpace.refreshSpace (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.IHangarSpace.destroy (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.IHangarSpace.isPremium (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.IHangarSpace.spaceInited (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.IHangarSpace.spaceID (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.IHangarSpace.spacePath (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.IHangarSpace.spaceLoading (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.IHangarSpace.inited (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.IHangarSpace.videoCameraController (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.IHangarSpace.updateVehicle (Runtime class dictionary)
- cgf_components.hangar_camera_manager - **IMPORTS** -> typing (Runtime module namespace reference)
- cgf_components.hangar_camera_manager - **IMPORTS** -> math (Runtime module namespace reference)
- cgf_components.hangar_camera_manager.CameraMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.hangar_camera_manager.FovComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.hangar_camera_manager.FovComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.FovComponent.value (Runtime property descriptor)
- cgf_components.hangar_camera_manager._FlightParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.hangar_camera_manager.HangarCameraYawFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.hangar_camera_manager.HangarCameraYawFilter - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraYawFilter.getNextYaw (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraYawFilter - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraYawFilter._HangarCameraYawFilter__refresh (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraYawFilter - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraYawFilter._HangarCameraYawFilter__normalize (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraYawFilter - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraYawFilter.toLimit (Runtime class dictionary)
- cgf_components.hangar_camera_manager - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- cgf_components.hangar_camera_manager.CameraFlightComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.hangar_camera_manager.CameraFlightComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.CameraFlightComponent.points (Runtime property descriptor)
- cgf_components.hangar_camera_manager.CameraFlightComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.CameraFlightComponent.cameraName (Runtime property descriptor)
- cgf_components.hangar_camera_manager.CameraFlightComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.CameraFlightComponent.duration (Runtime property descriptor)
- cgf_components.hangar_camera_manager.CameraFlightComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.CameraFlightComponent.easing (Runtime property descriptor)
- cgf_components.hangar_camera_manager.CameraFlightComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.CameraFlightComponent.motionBlur (Runtime property descriptor)
- cgf_components.hangar_camera_manager._DOFParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.hangar_camera_manager.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.ISettingsCore.clearStorages (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.ISettingsCore.isReady (Runtime property descriptor)
- cgf_components.hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.ISettingsCore.revertSettings (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.ISettingsCore.applySetting (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.ISettingsCore.fini (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.ISettingsCore.applyStorages (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.ISettingsCore.interfaceScale (Runtime property descriptor)
- cgf_components.hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.ISettingsCore.packSettings (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.ISettingsCore.isSettingChanged (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.ISettingsCore.clear (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.ISettingsCore.serverSettings (Runtime property descriptor)
- cgf_components.hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.ISettingsCore.init (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.ISettingsCore.previewSetting (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.ISettingsCore.getSetting (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.ISettingsCore.getApplyMethod (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.ISettingsCore.storages (Runtime property descriptor)
- cgf_components.hangar_camera_manager.ISettingsCore - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.ISettingsCore.options (Runtime property descriptor)
- cgf_components.hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.ISettingsCore.applySettings (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.ISettingsCore.confirmChanges (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem.setMinDist (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem.update (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem.activateCamera (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem.cameraExists (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem.moveCamera (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem.tick (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem.switchToTank (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)
- cgf_components.hangar_camera_manager - **IMPORTS** -> logging (Runtime module namespace reference)
- cgf_components.hangar_camera_manager.HangarCameraParallax - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- cgf_components.hangar_camera_manager.HangarCameraParallax - **INHERITS** -> helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- cgf_components.hangar_camera_manager.HangarCameraParallax - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__onSettingsChanged (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraParallax - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraParallax.setEnabled (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraParallax - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraParallax.activate (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraParallax - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__checkToSkipUpdate (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraParallax - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__handleKeyEvent (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraParallax - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__onForceDisable (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraParallax - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraParallax.initialize (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraParallax - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__handleIdleCameraActivation (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraParallax - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraParallax.isActive (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraParallax - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraParallax.deactivate (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraParallax - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__update (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraParallax - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__getClampedCursor (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraParallax - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraParallax.destroy (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraParallax - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager.HangarCameraParallax.onWindowAccessibilityChanged (Runtime class dictionary)
- cgf_components.hangar_camera_manager.CameraComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.hangar_camera_manager.CameraComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.CameraComponent.name (Runtime property descriptor)
- cgf_components.hangar_camera_manager.CameraComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.CameraComponent.fluency (Runtime property descriptor)
- cgf_components.hangar_camera_manager.CameraComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.CameraComponent.rotationSensitivity (Runtime property descriptor)
- cgf_components.hangar_camera_manager.CameraComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.CameraComponent.zoomSensitivity (Runtime property descriptor)
- cgf_components.hangar_camera_manager.ShiftComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.hangar_camera_manager.ShiftComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.ShiftComponent.shiftPivotDistances (Runtime property descriptor)
- cgf_components.hangar_camera_manager.ShiftComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.ShiftComponent.pivotHalfTimeMultiplier (Runtime property descriptor)
- cgf_components.hangar_camera_manager.ShiftComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.ShiftComponent.shiftPivotLows (Runtime property descriptor)
- cgf_components.hangar_camera_manager - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- cgf_components.hangar_camera_manager.DofComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.hangar_camera_manager.DofComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.DofComponent.farDist (Runtime property descriptor)
- cgf_components.hangar_camera_manager.DofComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.DofComponent.nearStart (Runtime property descriptor)
- cgf_components.hangar_camera_manager.DofComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.DofComponent.farStart (Runtime property descriptor)
- cgf_components.hangar_camera_manager.DofComponent - **DECLARES_PROPERTY** -> cgf_components.hangar_camera_manager.DofComponent.nearDist (Runtime property descriptor)
- cgf_components.hangar_camera_manager._MouseMoveParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.hangar_camera_manager._MouseMoveParams - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager._MouseMoveParams.updateLength (Runtime class dictionary)
- cgf_components.hangar_camera_manager._MouseMoveParams - **DECLARES_METHOD** -> cgf_components.hangar_camera_manager._MouseMoveParams.setPivotShifts (Runtime class dictionary)
- cgf_components.hangar_camera_manager.CameraRelatedEvents - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- cgf_components.hangar_camera_manager.VehicleToCameraAlignmentComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.hangar_camera_manager.WeakMethodProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.hangar_camera_manager - **IMPORTS** -> Event (Runtime module namespace reference)