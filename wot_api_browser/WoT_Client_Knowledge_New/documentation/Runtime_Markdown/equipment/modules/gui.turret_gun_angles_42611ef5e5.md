# gui.turret_gun_angles

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.turret_gun_angles
- **Objects:** 16
- **Updated:** 2026-12-02 11:17:41

## Objects

### gui.turret_gun_angles

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/turret_gun_angles.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ITurretAndGunAngles", 
    "TurretAndGunAngles", 
    "absolute_import", 
    "hangarCFG"
  ]
}

**Additional Topics:** User Interface, Turrets and Guns

### gui.turret_gun_angles.ITurretAndGunAngles

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "destroy", 
    "getGunPitch", 
    "getTurretYaw", 
    "init", 
    "reset", 
    "set"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Turrets and Guns

### gui.turret_gun_angles.ITurretAndGunAngles.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.turret_gun_angles.ITurretAndGunAngles"
}

**Additional Topics:** Damage and Destruction, User Interface, Turrets and Guns

### gui.turret_gun_angles.ITurretAndGunAngles.getGunPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.turret_gun_angles.ITurretAndGunAngles"
}

**Additional Topics:** User Interface, Turrets and Guns

### gui.turret_gun_angles.ITurretAndGunAngles.getTurretYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.turret_gun_angles.ITurretAndGunAngles"
}

**Additional Topics:** User Interface, Turrets and Guns

### gui.turret_gun_angles.ITurretAndGunAngles.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.turret_gun_angles.ITurretAndGunAngles"
}

**Additional Topics:** User Interface, Turrets and Guns

### gui.turret_gun_angles.ITurretAndGunAngles.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.turret_gun_angles.ITurretAndGunAngles"
}

**Additional Topics:** User Interface, Turrets and Guns

### gui.turret_gun_angles.ITurretAndGunAngles.set

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.turret_gun_angles.ITurretAndGunAngles"
}

**Additional Topics:** User Interface, Turrets and Guns

### gui.turret_gun_angles.TurretAndGunAngles

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "getGunPitch", 
    "getTurretYaw", 
    "init", 
    "reset", 
    "set"
  ], 
  "bases": [
    "skeletons.gui.turret_gun_angles.ITurretAndGunAngles"
  ]
}

**Additional Topics:** User Interface, Turrets and Guns

### gui.turret_gun_angles.TurretAndGunAngles.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.turret_gun_angles.TurretAndGunAngles"
}

**Additional Topics:** Damage and Destruction, User Interface, Turrets and Guns

### gui.turret_gun_angles.TurretAndGunAngles.getGunPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.turret_gun_angles.TurretAndGunAngles"
}

**Additional Topics:** User Interface, Turrets and Guns

### gui.turret_gun_angles.TurretAndGunAngles.getTurretYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.turret_gun_angles.TurretAndGunAngles"
}

**Additional Topics:** User Interface, Turrets and Guns

### gui.turret_gun_angles.TurretAndGunAngles.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.turret_gun_angles.TurretAndGunAngles"
}

**Additional Topics:** User Interface, Turrets and Guns

### gui.turret_gun_angles.TurretAndGunAngles.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.turret_gun_angles.TurretAndGunAngles"
}

**Additional Topics:** User Interface, Turrets and Guns

### gui.turret_gun_angles.TurretAndGunAngles.set

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.turret_gun_angles.TurretAndGunAngles"
}

**Additional Topics:** User Interface, Turrets and Guns

### gui.turret_gun_angles.hangarCFG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Turrets and Guns

## Relationships

- gui.turret_gun_angles.TurretAndGunAngles - **INHERITS** -> skeletons.gui.turret_gun_angles.ITurretAndGunAngles (Runtime class __bases__)
- gui.turret_gun_angles.TurretAndGunAngles - **DECLARES_METHOD** -> gui.turret_gun_angles.TurretAndGunAngles.reset (Runtime class dictionary)
- gui.turret_gun_angles.TurretAndGunAngles - **DECLARES_METHOD** -> gui.turret_gun_angles.TurretAndGunAngles.set (Runtime class dictionary)
- gui.turret_gun_angles.TurretAndGunAngles - **DECLARES_METHOD** -> gui.turret_gun_angles.TurretAndGunAngles.getGunPitch (Runtime class dictionary)
- gui.turret_gun_angles.TurretAndGunAngles - **DECLARES_METHOD** -> gui.turret_gun_angles.TurretAndGunAngles.getTurretYaw (Runtime class dictionary)
- gui.turret_gun_angles.TurretAndGunAngles - **DECLARES_METHOD** -> gui.turret_gun_angles.TurretAndGunAngles.init (Runtime class dictionary)
- gui.turret_gun_angles.TurretAndGunAngles - **DECLARES_METHOD** -> gui.turret_gun_angles.TurretAndGunAngles.destroy (Runtime class dictionary)
- gui.turret_gun_angles.ITurretAndGunAngles - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.turret_gun_angles.ITurretAndGunAngles - **DECLARES_METHOD** -> gui.turret_gun_angles.ITurretAndGunAngles.reset (Runtime class dictionary)
- gui.turret_gun_angles.ITurretAndGunAngles - **DECLARES_METHOD** -> gui.turret_gun_angles.ITurretAndGunAngles.init (Runtime class dictionary)
- gui.turret_gun_angles.ITurretAndGunAngles - **DECLARES_METHOD** -> gui.turret_gun_angles.ITurretAndGunAngles.set (Runtime class dictionary)
- gui.turret_gun_angles.ITurretAndGunAngles - **DECLARES_METHOD** -> gui.turret_gun_angles.ITurretAndGunAngles.getGunPitch (Runtime class dictionary)
- gui.turret_gun_angles.ITurretAndGunAngles - **DECLARES_METHOD** -> gui.turret_gun_angles.ITurretAndGunAngles.destroy (Runtime class dictionary)
- gui.turret_gun_angles.ITurretAndGunAngles - **DECLARES_METHOD** -> gui.turret_gun_angles.ITurretAndGunAngles.getTurretYaw (Runtime class dictionary)