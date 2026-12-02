# projectile_trajectory

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Ballistics and Shells
- **Identifier:** REPL://module/projectile_trajectory
- **Objects:** 4
- **Updated:** 2026-12-02 11:22:30

## Objects

### projectile_trajectory

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/projectile_trajectory.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BigWorld", 
    "Math", 
    "absolute_import", 
    "computeProjectileTrajectory", 
    "computeProjectileTrajectoryWithEnd", 
    "division", 
    "getShotAngles"
  ]
}

**Additional Topics:** Equipment and Consumables

### projectile_trajectory.computeProjectileTrajectory

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

wg_computeProjectileTrajectory(arg0: Vector3, arg1: Vector3, arg2: Vector3, arg3: float, arg4: float) -> BW::ScriptList

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### projectile_trajectory.computeProjectileTrajectoryWithEnd

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

wg_computeProjectileTrajectoryWithEnd(arg0: Vector3, arg1: Vector3, arg2: Vector3, arg3: Vector3, arg4: float) -> BW::ScriptList

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### projectile_trajectory.getShotAngles

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- projectile_trajectory - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- projectile_trajectory - **IMPORTS** -> Math (Runtime module namespace reference)