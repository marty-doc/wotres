# VisualScriptEquipmentPublic

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/VisualScriptEquipmentPublic
- **Objects:** 15
- **Updated:** 2026-12-02 10:57:11

## Objects

### VisualScriptEquipmentPublic

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/VisualScriptEquipmentPublic.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "STAGES", 
    "VisualScriptEquipment", 
    "VisualScriptEquipmentPublic", 
    "absolute_import", 
    "getVisualScriptEquipmentPublicState"
  ]
}

### VisualScriptEquipmentPublic.STAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

### VisualScriptEquipmentPublic.STAGES.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VisualScriptEquipmentPublic.STAGES"
}

### VisualScriptEquipmentPublic.VisualScriptEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_VisualScriptEquipment__sessionProvider", 
    "_VisualScriptEquipment__update", 
    "_onAvatarReady", 
    "canActivate", 
    "onDestroy", 
    "set_equipmentState", 
    "set_errorState", 
    "update"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### VisualScriptEquipmentPublic.VisualScriptEquipment._VisualScriptEquipment__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VisualScriptEquipmentPublic.VisualScriptEquipment"
}

### VisualScriptEquipmentPublic.VisualScriptEquipment._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VisualScriptEquipmentPublic.VisualScriptEquipment"
}

**Additional Topics:** Entities and Components

### VisualScriptEquipmentPublic.VisualScriptEquipment.canActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VisualScriptEquipmentPublic.VisualScriptEquipment"
}

### VisualScriptEquipmentPublic.VisualScriptEquipment.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VisualScriptEquipmentPublic.VisualScriptEquipment"
}

**Additional Topics:** Damage and Destruction

### VisualScriptEquipmentPublic.VisualScriptEquipment.set_equipmentState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VisualScriptEquipmentPublic.VisualScriptEquipment"
}

### VisualScriptEquipmentPublic.VisualScriptEquipment.set_errorState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VisualScriptEquipmentPublic.VisualScriptEquipment"
}

### VisualScriptEquipmentPublic.VisualScriptEquipment.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VisualScriptEquipmentPublic.VisualScriptEquipment"
}

### VisualScriptEquipmentPublic.VisualScriptEquipmentPublic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_onAvatarReady", 
    "set_equipmentStatePublic"
  ], 
  "bases": [
    "VisualScriptEquipment.VisualScriptEquipment"
  ]
}

### VisualScriptEquipmentPublic.VisualScriptEquipmentPublic._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VisualScriptEquipmentPublic.VisualScriptEquipmentPublic"
}

**Additional Topics:** Entities and Components

### VisualScriptEquipmentPublic.VisualScriptEquipmentPublic.set_equipmentStatePublic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VisualScriptEquipmentPublic.VisualScriptEquipmentPublic"
}

### VisualScriptEquipmentPublic.getVisualScriptEquipmentPublicState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fixedDict)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- VisualScriptEquipmentPublic.VisualScriptEquipment - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- VisualScriptEquipmentPublic.VisualScriptEquipment - **DECLARES_METHOD** -> VisualScriptEquipmentPublic.VisualScriptEquipment.set_errorState (Runtime class dictionary)
- VisualScriptEquipmentPublic.VisualScriptEquipment - **DECLARES_METHOD** -> VisualScriptEquipmentPublic.VisualScriptEquipment._VisualScriptEquipment__update (Runtime class dictionary)
- VisualScriptEquipmentPublic.VisualScriptEquipment - **DECLARES_METHOD** -> VisualScriptEquipmentPublic.VisualScriptEquipment._onAvatarReady (Runtime class dictionary)
- VisualScriptEquipmentPublic.VisualScriptEquipment - **DECLARES_METHOD** -> VisualScriptEquipmentPublic.VisualScriptEquipment.onDestroy (Runtime class dictionary)
- VisualScriptEquipmentPublic.VisualScriptEquipment - **DECLARES_METHOD** -> VisualScriptEquipmentPublic.VisualScriptEquipment.update (Runtime class dictionary)
- VisualScriptEquipmentPublic.VisualScriptEquipment - **DECLARES_METHOD** -> VisualScriptEquipmentPublic.VisualScriptEquipment.set_equipmentState (Runtime class dictionary)
- VisualScriptEquipmentPublic.VisualScriptEquipment - **DECLARES_METHOD** -> VisualScriptEquipmentPublic.VisualScriptEquipment.canActivate (Runtime class dictionary)
- VisualScriptEquipmentPublic.VisualScriptEquipmentPublic - **INHERITS** -> VisualScriptEquipment.VisualScriptEquipment (Runtime class __bases__)
- VisualScriptEquipmentPublic.VisualScriptEquipmentPublic - **DECLARES_METHOD** -> VisualScriptEquipmentPublic.VisualScriptEquipmentPublic.set_equipmentStatePublic (Runtime class dictionary)
- VisualScriptEquipmentPublic.VisualScriptEquipmentPublic - **DECLARES_METHOD** -> VisualScriptEquipmentPublic.VisualScriptEquipmentPublic._onAvatarReady (Runtime class dictionary)
- VisualScriptEquipmentPublic.STAGES - **DECLARES_METHOD** -> VisualScriptEquipmentPublic.STAGES.toString (Runtime class dictionary)