# OfflineMapCreator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/OfflineMapCreator
- **Objects:** 38
- **Updated:** 2026-12-02 10:57:00

## Objects

### OfflineMapCreator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/OfflineMapCreator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BigWorld", 
    "IMapActivities", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "Math", 
    "OfflineMapCreator", 
    "_CAM_DIST_CONSTR", 
    "_CAM_FLUENCY", 
    "_CAM_PITCH_CONSTR", 
    "_CAM_PIVOT_POS", 
    "_CAM_SENS", 
    "_CAM_START_ANGLES", 
    "_CAM_START_DIST", 
    "_CAM_START_TARGET_POS", 
    "_CAM_YAW_CONSTR", 
    "_CFG", 
    "_EMBLEMS_ALPHA_DAMAGED", 
    "_EMBLEMS_ALPHA_UNDAMAGED", 
    "_SHADOW_LIGHT_DIR", 
    "_SPACE_NAME", 
    "_V_START_ANGLES", 
    "_V_START_POS", 
    "absolute_import", 
    "constants", 
    "dependency", 
    "g_cache", 
    "g_offlineMapCreator", 
    "math", 
    "viewitems", 
    "viewvalues"
  ]
}

### OfflineMapCreator.IMapActivities

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "generateOfflineActivities", 
    "setPauseVisuals", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### OfflineMapCreator.IMapActivities.generateOfflineActivities

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "OfflineMapCreator.IMapActivities"
}

### OfflineMapCreator.IMapActivities.setPauseVisuals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPause)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OfflineMapCreator.IMapActivities"
}

### OfflineMapCreator.IMapActivities.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, targetTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OfflineMapCreator.IMapActivities"
}

### OfflineMapCreator.IMapActivities.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OfflineMapCreator.IMapActivities"
}

### OfflineMapCreator.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### OfflineMapCreator.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### OfflineMapCreator.OfflineMapCreator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "Active", 
    "SetActive", 
    "_OfflineMapCreator__getArenaTypeId", 
    "_OfflineMapCreator__loadCfg", 
    "_OfflineMapCreator__setupCamera", 
    "_clamp", 
    "arenaId", 
    "cancel", 
    "create", 
    "destroy", 
    "mapActivities", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### OfflineMapCreator.OfflineMapCreator.Active

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OfflineMapCreator.OfflineMapCreator"
}

### OfflineMapCreator.OfflineMapCreator.SetActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OfflineMapCreator.OfflineMapCreator"
}

### OfflineMapCreator.OfflineMapCreator._OfflineMapCreator__getArenaTypeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OfflineMapCreator.OfflineMapCreator"
}

**Additional Topics:** Battle Logic

### OfflineMapCreator.OfflineMapCreator._OfflineMapCreator__loadCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, t, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OfflineMapCreator.OfflineMapCreator"
}

### OfflineMapCreator.OfflineMapCreator._OfflineMapCreator__setupCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OfflineMapCreator.OfflineMapCreator"
}

**Additional Topics:** Camera and View

### OfflineMapCreator.OfflineMapCreator._clamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, minVal, maxVal, val)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OfflineMapCreator.OfflineMapCreator"
}

### OfflineMapCreator.OfflineMapCreator.arenaId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OfflineMapCreator.OfflineMapCreator"
}

**Additional Topics:** Battle Logic

### OfflineMapCreator.OfflineMapCreator.cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OfflineMapCreator.OfflineMapCreator"
}

### OfflineMapCreator.OfflineMapCreator.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OfflineMapCreator.OfflineMapCreator"
}

### OfflineMapCreator.OfflineMapCreator.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OfflineMapCreator.OfflineMapCreator"
}

**Additional Topics:** Damage and Destruction

### OfflineMapCreator.OfflineMapCreator.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OfflineMapCreator.OfflineMapCreator"
}

### OfflineMapCreator._CAM_DIST_CONSTR

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator._CAM_FLUENCY

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator._CAM_PITCH_CONSTR

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator._CAM_PIVOT_POS

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator._CAM_SENS

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator._CAM_START_ANGLES

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator._CAM_START_DIST

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator._CAM_START_TARGET_POS

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator._CAM_YAW_CONSTR

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator._EMBLEMS_ALPHA_DAMAGED

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Damage and Destruction

### OfflineMapCreator._EMBLEMS_ALPHA_UNDAMAGED

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Damage and Destruction

### OfflineMapCreator._SHADOW_LIGHT_DIR

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator._SPACE_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator._V_START_ANGLES

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator._V_START_POS

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator.g_offlineMapCreator

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    {
      "name": "_OfflineMapCreator__isActive", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_OfflineMapCreator__destroyFunc", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_OfflineMapCreator__arenaTypeID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_OfflineMapCreator__space", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_OfflineMapCreator__vEntityId", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_OfflineMapCreator__cam", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_OfflineMapCreator__loadingStatus", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_OfflineMapCreator__spaceMappingId", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_OfflineMapCreator__waitCallback", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "OfflineMapCreator.OfflineMapCreator"
}

### OfflineMapCreator.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### OfflineMapCreator.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- OfflineMapCreator.OfflineMapCreator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- OfflineMapCreator.OfflineMapCreator - **DECLARES_METHOD** -> OfflineMapCreator.OfflineMapCreator.reset (Runtime class dictionary)
- OfflineMapCreator.OfflineMapCreator - **DECLARES_METHOD** -> OfflineMapCreator.OfflineMapCreator._OfflineMapCreator__setupCamera (Runtime class dictionary)
- OfflineMapCreator.OfflineMapCreator - **DECLARES_METHOD** -> OfflineMapCreator.OfflineMapCreator._OfflineMapCreator__getArenaTypeId (Runtime class dictionary)
- OfflineMapCreator.OfflineMapCreator - **DECLARES_METHOD** -> OfflineMapCreator.OfflineMapCreator.create (Runtime class dictionary)
- OfflineMapCreator.OfflineMapCreator - **DECLARES_METHOD** -> OfflineMapCreator.OfflineMapCreator.cancel (Runtime class dictionary)
- OfflineMapCreator.OfflineMapCreator - **DECLARES_METHOD** -> OfflineMapCreator.OfflineMapCreator.arenaId (Runtime class dictionary)
- OfflineMapCreator.OfflineMapCreator - **DECLARES_METHOD** -> OfflineMapCreator.OfflineMapCreator.SetActive (Runtime class dictionary)
- OfflineMapCreator.OfflineMapCreator - **DECLARES_METHOD** -> OfflineMapCreator.OfflineMapCreator.Active (Runtime class dictionary)
- OfflineMapCreator.OfflineMapCreator - **DECLARES_METHOD** -> OfflineMapCreator.OfflineMapCreator.destroy (Runtime class dictionary)
- OfflineMapCreator.OfflineMapCreator - **DECLARES_METHOD** -> OfflineMapCreator.OfflineMapCreator._clamp (Runtime class dictionary)
- OfflineMapCreator.OfflineMapCreator - **DECLARES_METHOD** -> OfflineMapCreator.OfflineMapCreator._OfflineMapCreator__loadCfg (Runtime class dictionary)
- OfflineMapCreator - **IMPORTS** -> constants (Runtime module namespace reference)
- OfflineMapCreator - **IMPORTS** -> Math (Runtime module namespace reference)
- OfflineMapCreator - **IMPORTS** -> math (Runtime module namespace reference)
- OfflineMapCreator - **EXPOSES_RUNTIME_INSTANCE** -> OfflineMapCreator.OfflineMapCreator (Instance found in module global namespace)
- OfflineMapCreator.IMapActivities - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- OfflineMapCreator.IMapActivities - **DECLARES_METHOD** -> OfflineMapCreator.IMapActivities.start (Runtime class dictionary)
- OfflineMapCreator.IMapActivities - **DECLARES_METHOD** -> OfflineMapCreator.IMapActivities.setPauseVisuals (Runtime class dictionary)
- OfflineMapCreator.IMapActivities - **DECLARES_METHOD** -> OfflineMapCreator.IMapActivities.generateOfflineActivities (Runtime class dictionary)
- OfflineMapCreator.IMapActivities - **DECLARES_METHOD** -> OfflineMapCreator.IMapActivities.stop (Runtime class dictionary)
- OfflineMapCreator - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- OfflineMapCreator - **IMPORTS** -> BigWorld (Runtime module namespace reference)