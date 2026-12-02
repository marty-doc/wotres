# gui.armor_flashlight.utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Armor and Protection
- **Identifier:** REPL://module/gui.armor_flashlight.utils
- **Objects:** 7
- **Updated:** 2026-12-02 11:03:52

## Objects

### gui.armor_flashlight.utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/armor_flashlight/utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ArmorFlashlightHideReason", 
    "TankPartNames", 
    "_convertMatInfo", 
    "getAllMatInfos", 
    "typing", 
    "vehicles"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.armor_flashlight.utils.ArmorFlashlightHideReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "HE_ROCKET_AIMING_MODE", 
    "USER_HIDDEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.armor_flashlight.utils.TankPartNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.armor_flashlight.utils.TankPartNames.getActualNodeNameByPartName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.utils.TankPartNames"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles, XML and Game Configuration

### gui.armor_flashlight.utils.TankPartNames.getIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.utils.TankPartNames"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.armor_flashlight.utils._convertMatInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (matInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.armor_flashlight.utils.getAllMatInfos

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.armor_flashlight.utils.TankPartNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.armor_flashlight.utils.TankPartNames - **DECLARES_METHOD** -> gui.armor_flashlight.utils.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- gui.armor_flashlight.utils.TankPartNames - **DECLARES_METHOD** -> gui.armor_flashlight.utils.TankPartNames.getIdx (Runtime class dictionary)
- gui.armor_flashlight.utils.ArmorFlashlightHideReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.armor_flashlight.utils - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.armor_flashlight.utils - **IMPORTS** -> items.vehicles (Runtime module namespace reference)