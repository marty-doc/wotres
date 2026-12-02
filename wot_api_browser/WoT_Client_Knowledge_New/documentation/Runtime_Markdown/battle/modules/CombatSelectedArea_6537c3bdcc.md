# CombatSelectedArea

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/CombatSelectedArea
- **Objects:** 27
- **Updated:** 2026-12-02 10:56:46

## Objects

### CombatSelectedArea

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/CombatSelectedArea.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "COLOR_WHITE", 
    "CombatSelectedArea", 
    "DEFAULT_RADIUS_MODEL", 
    "DEFAULT_ROTATE_MODEL", 
    "MARKER_HEIGHT", 
    "Math", 
    "OVER_TERRAIN_HEIGHT", 
    "SERVER_TICK_LENGTH", 
    "absolute_import", 
    "division", 
    "math_utils"
  ]
}

**Additional Topics:** Equipment and Consumables

### CombatSelectedArea.CombatSelectedArea

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "addLine", 
    "area", 
    "destroy", 
    "enableAccurateCollision", 
    "enableWaterCollision", 
    "pointInside", 
    "pointInsideCircle", 
    "position", 
    "relocate", 
    "setColor", 
    "setConstrainToArenaBounds", 
    "setGUIVisible", 
    "setMaxHeight", 
    "setNextPosition", 
    "setOverTerrainOffset", 
    "setSelectingDirection", 
    "setup", 
    "setupDefault", 
    "update", 
    "updateSize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### CombatSelectedArea.CombatSelectedArea.addLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, color, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CombatSelectedArea.CombatSelectedArea"
}

**Additional Topics:** Equipment and Consumables

### CombatSelectedArea.CombatSelectedArea.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CombatSelectedArea.CombatSelectedArea"
}

**Additional Topics:** Equipment and Consumables

### CombatSelectedArea.CombatSelectedArea.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CombatSelectedArea.CombatSelectedArea"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### CombatSelectedArea.CombatSelectedArea.enableAccurateCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CombatSelectedArea.CombatSelectedArea"
}

**Additional Topics:** Equipment and Consumables

### CombatSelectedArea.CombatSelectedArea.enableWaterCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CombatSelectedArea.CombatSelectedArea"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### CombatSelectedArea.CombatSelectedArea.pointInside

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CombatSelectedArea.CombatSelectedArea"
}

**Additional Topics:** Equipment and Consumables

### CombatSelectedArea.CombatSelectedArea.pointInsideCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, point, radius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CombatSelectedArea.CombatSelectedArea"
}

**Additional Topics:** Equipment and Consumables

### CombatSelectedArea.CombatSelectedArea.position

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CombatSelectedArea.CombatSelectedArea"
}

**Additional Topics:** Equipment and Consumables

### CombatSelectedArea.CombatSelectedArea.relocate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CombatSelectedArea.CombatSelectedArea"
}

**Additional Topics:** Equipment and Consumables

### CombatSelectedArea.CombatSelectedArea.setColor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CombatSelectedArea.CombatSelectedArea"
}

**Additional Topics:** Equipment and Consumables

### CombatSelectedArea.CombatSelectedArea.setConstrainToArenaBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CombatSelectedArea.CombatSelectedArea"
}

**Additional Topics:** Equipment and Consumables

### CombatSelectedArea.CombatSelectedArea.setGUIVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CombatSelectedArea.CombatSelectedArea"
}

**Additional Topics:** Equipment and Consumables

### CombatSelectedArea.CombatSelectedArea.setMaxHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CombatSelectedArea.CombatSelectedArea"
}

**Additional Topics:** Equipment and Consumables

### CombatSelectedArea.CombatSelectedArea.setNextPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nextPosition, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CombatSelectedArea.CombatSelectedArea"
}

**Additional Topics:** Equipment and Consumables

### CombatSelectedArea.CombatSelectedArea.setOverTerrainOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CombatSelectedArea.CombatSelectedArea"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### CombatSelectedArea.CombatSelectedArea.setSelectingDirection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CombatSelectedArea.CombatSelectedArea"
}

**Additional Topics:** Equipment and Consumables

### CombatSelectedArea.CombatSelectedArea.setup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, direction, size, visualPath, color, marker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CombatSelectedArea.CombatSelectedArea"
}

**Additional Topics:** Equipment and Consumables

### CombatSelectedArea.CombatSelectedArea.setupDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, direction, size, marker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CombatSelectedArea.CombatSelectedArea"
}

**Additional Topics:** Equipment and Consumables

### CombatSelectedArea.CombatSelectedArea.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CombatSelectedArea.CombatSelectedArea"
}

**Additional Topics:** Equipment and Consumables

### CombatSelectedArea.CombatSelectedArea.updateSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CombatSelectedArea.CombatSelectedArea"
}

**Additional Topics:** Equipment and Consumables

### CombatSelectedArea.DEFAULT_RADIUS_MODEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

content/Interface/CheckPoint/CheckPoint.visual

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### CombatSelectedArea.DEFAULT_ROTATE_MODEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

content/Interface/TargetPoint/rectangle2_1.visual

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### CombatSelectedArea.MARKER_HEIGHT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### CombatSelectedArea.OVER_TERRAIN_HEIGHT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### CombatSelectedArea.SERVER_TICK_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Timers and Scheduling

## Relationships

- CombatSelectedArea.CombatSelectedArea - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CombatSelectedArea.CombatSelectedArea - **DECLARES_METHOD** -> CombatSelectedArea.CombatSelectedArea.setGUIVisible (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea - **DECLARES_METHOD** -> CombatSelectedArea.CombatSelectedArea.setMaxHeight (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea - **DECLARES_METHOD** -> CombatSelectedArea.CombatSelectedArea.update (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea - **DECLARES_METHOD** -> CombatSelectedArea.CombatSelectedArea.enableWaterCollision (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea - **DECLARES_METHOD** -> CombatSelectedArea.CombatSelectedArea.setConstrainToArenaBounds (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea - **DECLARES_METHOD** -> CombatSelectedArea.CombatSelectedArea.setupDefault (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea - **DECLARES_PROPERTY** -> CombatSelectedArea.CombatSelectedArea.position (Runtime property descriptor)
- CombatSelectedArea.CombatSelectedArea - **DECLARES_METHOD** -> CombatSelectedArea.CombatSelectedArea.relocate (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea - **DECLARES_METHOD** -> CombatSelectedArea.CombatSelectedArea.updateSize (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea - **DECLARES_METHOD** -> CombatSelectedArea.CombatSelectedArea.setColor (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea - **DECLARES_PROPERTY** -> CombatSelectedArea.CombatSelectedArea.area (Runtime property descriptor)
- CombatSelectedArea.CombatSelectedArea - **DECLARES_METHOD** -> CombatSelectedArea.CombatSelectedArea.setup (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea - **DECLARES_METHOD** -> CombatSelectedArea.CombatSelectedArea.setNextPosition (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea - **DECLARES_METHOD** -> CombatSelectedArea.CombatSelectedArea.addLine (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea - **DECLARES_METHOD** -> CombatSelectedArea.CombatSelectedArea.setSelectingDirection (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea - **DECLARES_METHOD** -> CombatSelectedArea.CombatSelectedArea.destroy (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea - **DECLARES_METHOD** -> CombatSelectedArea.CombatSelectedArea.enableAccurateCollision (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea - **DECLARES_METHOD** -> CombatSelectedArea.CombatSelectedArea.setOverTerrainOffset (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea - **DECLARES_METHOD** -> CombatSelectedArea.CombatSelectedArea.pointInside (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea - **DECLARES_METHOD** -> CombatSelectedArea.CombatSelectedArea.pointInsideCircle (Runtime class dictionary)
- CombatSelectedArea - **IMPORTS** -> math_utils (Runtime module namespace reference)
- CombatSelectedArea - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- CombatSelectedArea - **IMPORTS** -> Math (Runtime module namespace reference)