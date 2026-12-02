# grinch_common.cgf.missiles

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch_common.cgf.missiles
- **Objects:** 30
- **Updated:** 2026-12-02 11:00:33

## Objects

### grinch_common.cgf.missiles

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/common/grinch_common/cgf/missiles.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "CGF", 
    "CHASED_BY_MISSILE_COMPONENT_NAME", 
    "ComponentProperty", 
    "ExplosionAreaTriggerComponent", 
    "GrinchMissileCollisionComponent", 
    "GrinchMissileLauncherComponent", 
    "GrinchMissileLauncherStateComponent", 
    "GrinchTrackerComponent", 
    "HomingMovementComponent", 
    "LAUNCHER_CONTROLLER_COMPONENT_NAME", 
    "MissileLauncherStatuses", 
    "MissilePivotPoint", 
    "OnLinkedDisappearPrefabSpawner", 
    "OnMissileDisappearComponent", 
    "TRACKING_COMPONENT_NAME", 
    "Triggers", 
    "absolute_import", 
    "registerComponent"
  ]
}

### grinch_common.cgf.missiles.CHASED_BY_MISSILE_COMPONENT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

chased_by_missile

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.missiles.ComponentProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.missiles.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.missiles.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.missiles.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.missiles.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.missiles.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.missiles.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.missiles.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.missiles.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.missiles.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.missiles.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.missiles.ExplosionAreaTriggerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "maxDamage", 
    "maxDamageRange", 
    "minDamage", 
    "ownerID", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface

### grinch_common.cgf.missiles.GrinchMissileCollisionComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.missiles.GrinchMissileLauncherComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "category", 
    "currentState", 
    "domain", 
    "editorTitle", 
    "setState", 
    "updateVisual"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.missiles.GrinchMissileLauncherComponent.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.missiles.GrinchMissileLauncherComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.missiles.GrinchMissileLauncherComponent.updateVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, targetingComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.missiles.GrinchMissileLauncherComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.missiles.GrinchMissileLauncherStateComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "state"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.missiles.GrinchTrackerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### grinch_common.cgf.missiles.HomingMovementComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "isTracking", 
    "ownerID", 
    "prevPosition", 
    "target"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### grinch_common.cgf.missiles.HomingMovementComponent.isTracking

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.missiles.HomingMovementComponent"
}

**Additional Topics:** Vehicle Physics and Movement, Entities and Components, User Interface

### grinch_common.cgf.missiles.HomingMovementComponent.ownerID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.missiles.HomingMovementComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### grinch_common.cgf.missiles.HomingMovementComponent.prevPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.missiles.HomingMovementComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### grinch_common.cgf.missiles.HomingMovementComponent.target

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.missiles.HomingMovementComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### grinch_common.cgf.missiles.LAUNCHER_CONTROLLER_COMPONENT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

launcher_controller

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.missiles.MissileLauncherStatuses

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CANCEL_PREPARING", 
    "IDLE", 
    "PREPARING", 
    "RELOADING", 
    "SHOT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### grinch_common.cgf.missiles.MissileLauncherStatuses._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.missiles.MissileLauncherStatuses"
}

**Additional Topics:** Localization and Text

### grinch_common.cgf.missiles.MissilePivotPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.missiles.OnLinkedDisappearPrefabSpawner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "linkedComponent", 
    "prefab", 
    "useTransform"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.missiles.OnLinkedDisappearPrefabSpawner.prefab

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.missiles.OnLinkedDisappearPrefabSpawner"
}

### grinch_common.cgf.missiles.OnLinkedDisappearPrefabSpawner.useTransform

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.missiles.OnLinkedDisappearPrefabSpawner"
}

### grinch_common.cgf.missiles.OnMissileDisappearComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "editorTitle", 
    "linkedComponent", 
    "prefab", 
    "useTransform"
  ], 
  "bases": [
    "grinch_common.cgf.common_components.OnLinkedDisappearPrefabSpawner"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.missiles.TRACKING_COMPONENT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

target_locking_ability

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### grinch_common.cgf.missiles.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

## Relationships

- grinch_common.cgf.missiles.GrinchMissileCollisionComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.missiles.OnLinkedDisappearPrefabSpawner - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.missiles.OnLinkedDisappearPrefabSpawner - **DECLARES_METHOD** -> grinch_common.cgf.missiles.OnLinkedDisappearPrefabSpawner.prefab (Runtime class dictionary)
- grinch_common.cgf.missiles.OnLinkedDisappearPrefabSpawner - **DECLARES_METHOD** -> grinch_common.cgf.missiles.OnLinkedDisappearPrefabSpawner.useTransform (Runtime class dictionary)
- grinch_common.cgf.missiles.OnMissileDisappearComponent - **INHERITS** -> grinch_common.cgf.common_components.OnLinkedDisappearPrefabSpawner (Runtime class __bases__)
- grinch_common.cgf.missiles - **IMPORTS** -> Triggers (Runtime module namespace reference)
- grinch_common.cgf.missiles.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.missiles.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.missiles.ComponentProperty.index (Runtime property descriptor)
- grinch_common.cgf.missiles.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.missiles.ComponentProperty.name (Runtime property descriptor)
- grinch_common.cgf.missiles.ComponentProperty - **DECLARES_METHOD** -> grinch_common.cgf.missiles.ComponentProperty.applyIndex (Runtime class dictionary)
- grinch_common.cgf.missiles.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.missiles.ComponentProperty.ownerName (Runtime property descriptor)
- grinch_common.cgf.missiles.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.missiles.ComponentProperty.metadata (Runtime property descriptor)
- grinch_common.cgf.missiles.MissilePivotPoint - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.missiles.GrinchTrackerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.missiles.HomingMovementComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- grinch_common.cgf.missiles.HomingMovementComponent - **DECLARES_PROPERTY** -> grinch_common.cgf.missiles.HomingMovementComponent.target (Runtime property descriptor)
- grinch_common.cgf.missiles.HomingMovementComponent - **DECLARES_PROPERTY** -> grinch_common.cgf.missiles.HomingMovementComponent.isTracking (Runtime property descriptor)
- grinch_common.cgf.missiles.HomingMovementComponent - **DECLARES_PROPERTY** -> grinch_common.cgf.missiles.HomingMovementComponent.ownerID (Runtime property descriptor)
- grinch_common.cgf.missiles.HomingMovementComponent - **DECLARES_PROPERTY** -> grinch_common.cgf.missiles.HomingMovementComponent.prevPosition (Runtime property descriptor)
- grinch_common.cgf.missiles.MissileLauncherStatuses - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- grinch_common.cgf.missiles.MissileLauncherStatuses - **DECLARES_METHOD** -> grinch_common.cgf.missiles.MissileLauncherStatuses._member_type_ (Runtime class dictionary)
- grinch_common.cgf.missiles.GrinchMissileLauncherComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.missiles.GrinchMissileLauncherComponent - **DECLARES_METHOD** -> grinch_common.cgf.missiles.GrinchMissileLauncherComponent.updateVisual (Runtime class dictionary)
- grinch_common.cgf.missiles.GrinchMissileLauncherComponent - **DECLARES_METHOD** -> grinch_common.cgf.missiles.GrinchMissileLauncherComponent.setState (Runtime class dictionary)
- grinch_common.cgf.missiles - **IMPORTS** -> CGF (Runtime module namespace reference)
- grinch_common.cgf.missiles.ExplosionAreaTriggerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.missiles.GrinchMissileLauncherStateComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)