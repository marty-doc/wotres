# gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics
- **Objects:** 8
- **Updated:** 2026-12-02 11:16:58

## Objects

### gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/vehicle_mechanics/factories/engine_mechanics.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BaseMechanicFactory", 
    "ENGINE_MECHANIC_DETECTORS", 
    "EngineMechanicFactory", 
    "absolute_import", 
    "g_paramsCache", 
    "viewitems"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getMechanicsChecks", 
    "_getMechanicsParams", 
    "getMechanics"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_mechanics.interfaces.IMechanicFactory"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory._getMechanicsChecks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guiItem, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory._getMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.EngineMechanicFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getMechanicsChecks"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.EngineMechanicFactory._getMechanicsChecks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guiItem, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.EngineMechanicFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.EngineMechanicFactory - **INHERITS** -> gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.EngineMechanicFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.EngineMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory - **INHERITS** -> gui.shared.gui_items.vehicle_mechanics.interfaces.IMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory.getMechanics (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory._getMechanicsParams (Runtime class dictionary)