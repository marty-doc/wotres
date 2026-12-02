# gui.battle_control.minimap_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.minimap_utils
- **Objects:** 19
- **Updated:** 2026-12-02 11:04:20

## Objects

### gui.battle_control.minimap_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/minimap_utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "AOI", 
    "AOI_TO_FAR_TIME", 
    "BigWorld", 
    "EPIC_MINIMAP_HIT_AREA", 
    "MINIMAP_SIZE", 
    "Math", 
    "_MAX_SIZE_INDEX", 
    "_METERS_TO_KILOMETERS", 
    "absolute_import", 
    "division", 
    "getCellIdFromPosition", 
    "getCellName", 
    "getMinimapBasePingScale", 
    "getPositionByCellIndex", 
    "getPositionByLocal", 
    "isVehicleInAOI", 
    "makePointInBBoxMatrix", 
    "makePointMatrixByLocal", 
    "makePositionAndScaleMatrix", 
    "makePositionMatrix", 
    "makeScaleMatrix", 
    "math", 
    "math_utils", 
    "metersToMinimapPixels", 
    "old_div", 
    "string"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.minimap_utils.AOI

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CIRCULAR_AOI_MARGIN", 
    "ENABLE_MANUAL_RULES", 
    "UPDATE_INTERVAL", 
    "VEHICLE_CIRCULAR_AOI_RADIUS", 
    "VEHICLE_CIRCULAR_AOI_RADIUS_HYSTERESIS_MARGIN"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.minimap_utils.AOI_TO_FAR_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.minimap_utils.EPIC_MINIMAP_HIT_AREA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

210

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.minimap_utils._MAX_SIZE_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.minimap_utils._METERS_TO_KILOMETERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.001

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.minimap_utils.getCellIdFromPosition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (desiredShotPoint, boundingBox, dimensions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.minimap_utils.getCellName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cellId, dimensions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.minimap_utils.getMinimapBasePingScale

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (minimapSizeIndex, minScale, maxScale)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.minimap_utils.getPositionByCellIndex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cellIndex, bottomLeft, upperRight, dimensions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.minimap_utils.getPositionByLocal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (localX, localY, bottomLeft, upperRight)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.minimap_utils.isVehicleInAOI

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (matrix, estimateRadius)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Vehicles

### gui.battle_control.minimap_utils.makePointInBBoxMatrix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (position, bottomLeft, upperRight)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.minimap_utils.makePointMatrixByLocal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (localX, localY, bottomLeft, upperRight)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.minimap_utils.makePositionAndScaleMatrix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (position, scale)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.minimap_utils.makePositionMatrix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (position)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.minimap_utils.makeScaleMatrix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (scale)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.minimap_utils.metersToMinimapPixels

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (minSize, maxSize)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.minimap_utils.old_div

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

## Relationships

- gui.battle_control.minimap_utils - **IMPORTS** -> string (Runtime module namespace reference)
- gui.battle_control.minimap_utils - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.battle_control.minimap_utils - **IMPORTS** -> math_utils (Runtime module namespace reference)
- gui.battle_control.minimap_utils - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.minimap_utils - **IMPORTS** -> math (Runtime module namespace reference)