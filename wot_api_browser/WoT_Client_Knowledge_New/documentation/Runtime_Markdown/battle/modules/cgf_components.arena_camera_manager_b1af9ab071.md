# cgf_components.arena_camera_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/cgf_components.arena_camera_manager
- **Objects:** 12
- **Updated:** 2026-12-02 10:57:52

## Objects

### cgf_components.arena_camera_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/arena_camera_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ArenaCameraSystem", 
    "CGF", 
    "CameraComponent", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.arena_camera_manager.ArenaCameraSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CameraActivated", 
    "CameraDeactivated", 
    "Reactions", 
    "getCameraTransform", 
    "onCameraAdded", 
    "onCameraRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.arena_camera_manager.ArenaCameraSystem.getCameraTransform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.arena_camera_manager.ArenaCameraSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.arena_camera_manager.ArenaCameraSystem.onCameraAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraComponent, transformComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.arena_camera_manager.ArenaCameraSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.arena_camera_manager.ArenaCameraSystem.onCameraRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.arena_camera_manager.ArenaCameraSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.arena_camera_manager.ArenaCameraSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.arena_camera_manager.ArenaCameraSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.arena_camera_manager.CameraComponent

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

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.arena_camera_manager.CameraComponent.fluency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.arena_camera_manager.CameraComponent"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.arena_camera_manager.CameraComponent.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.arena_camera_manager.CameraComponent"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.arena_camera_manager.CameraComponent.rotationSensitivity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.arena_camera_manager.CameraComponent"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.arena_camera_manager.CameraComponent.zoomSensitivity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.arena_camera_manager.CameraComponent"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### cgf_components.arena_camera_manager._logger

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

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- cgf_components.arena_camera_manager - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- cgf_components.arena_camera_manager.CameraComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.arena_camera_manager.CameraComponent - **DECLARES_PROPERTY** -> cgf_components.arena_camera_manager.CameraComponent.name (Runtime property descriptor)
- cgf_components.arena_camera_manager.CameraComponent - **DECLARES_PROPERTY** -> cgf_components.arena_camera_manager.CameraComponent.fluency (Runtime property descriptor)
- cgf_components.arena_camera_manager.CameraComponent - **DECLARES_PROPERTY** -> cgf_components.arena_camera_manager.CameraComponent.rotationSensitivity (Runtime property descriptor)
- cgf_components.arena_camera_manager.CameraComponent - **DECLARES_PROPERTY** -> cgf_components.arena_camera_manager.CameraComponent.zoomSensitivity (Runtime property descriptor)
- cgf_components.arena_camera_manager - **IMPORTS** -> logging (Runtime module namespace reference)
- cgf_components.arena_camera_manager.ArenaCameraSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.arena_camera_manager.ArenaCameraSystem - **DECLARES_METHOD** -> cgf_components.arena_camera_manager.ArenaCameraSystem.update (Runtime class dictionary)
- cgf_components.arena_camera_manager.ArenaCameraSystem - **DECLARES_METHOD** -> cgf_components.arena_camera_manager.ArenaCameraSystem.onCameraRemoved (Runtime class dictionary)
- cgf_components.arena_camera_manager.ArenaCameraSystem - **DECLARES_METHOD** -> cgf_components.arena_camera_manager.ArenaCameraSystem.getCameraTransform (Runtime class dictionary)
- cgf_components.arena_camera_manager.ArenaCameraSystem - **DECLARES_METHOD** -> cgf_components.arena_camera_manager.ArenaCameraSystem.onCameraAdded (Runtime class dictionary)
- cgf_components.arena_camera_manager - **IMPORTS** -> CGF (Runtime module namespace reference)