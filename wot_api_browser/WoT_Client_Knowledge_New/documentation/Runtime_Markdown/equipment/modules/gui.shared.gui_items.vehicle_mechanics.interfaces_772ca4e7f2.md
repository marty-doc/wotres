# gui.shared.gui_items.vehicle_mechanics.interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.vehicle_mechanics.interfaces
- **Objects:** 6
- **Updated:** 2026-12-02 11:16:58

## Objects

### gui.shared.gui_items.vehicle_mechanics.interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/vehicle_mechanics/interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "IMechanicFactory", 
    "Optional", 
    "Set", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.interfaces.IMechanicFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getMechanics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.interfaces.IMechanicFactory.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.interfaces.IMechanicFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.interfaces.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.interfaces.Set

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.interfaces.Set._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.interfaces.Set"
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.shared.gui_items.vehicle_mechanics.interfaces.Set - **INHERITS** -> __builtin__.set (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.interfaces.Set - **INHERITS** -> typing.MutableSet (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.interfaces.Set - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.interfaces.Set._gorg (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.interfaces - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_mechanics.interfaces.IMechanicFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.interfaces.IMechanicFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.interfaces.IMechanicFactory.getMechanics (Runtime class dictionary)