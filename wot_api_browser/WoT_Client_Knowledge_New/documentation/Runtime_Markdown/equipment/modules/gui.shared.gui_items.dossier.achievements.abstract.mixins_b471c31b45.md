# gui.shared.gui_items.dossier.achievements.abstract.mixins

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.dossier.achievements.abstract.mixins
- **Objects:** 17
- **Updated:** 2026-12-02 11:16:37

## Objects

### gui.shared.gui_items.dossier.achievements.abstract.mixins

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/dossier/achievements/abstract/mixins/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "Deprecated", 
    "Fortification", 
    "HasVehicleList", 
    "HasVehiclesList", 
    "NoProgressBar", 
    "Quest", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "checkIsValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.checkIsValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, block, name, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "checkIsValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification.checkIsValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, block, name, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehiclesList

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "VehicleData", 
    "_LIST_NAME", 
    "_getVehiclesDescrsList", 
    "_sortKey", 
    "getVehiclesData", 
    "getVehiclesListTitle", 
    "hasVehiclesList", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehiclesList.VehicleData

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

VehicleData(name, nation, level, type, icon, innationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehiclesList"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehiclesList._getVehiclesDescrsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehiclesList"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehiclesList._sortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, v)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehiclesList"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehiclesList.getVehiclesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehiclesList"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehiclesList.getVehiclesListTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehiclesList"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehiclesList.hasVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehiclesList"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_readLevelUpTotalValue", 
    "_readLevelUpValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar._readLevelUpTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar._readLevelUpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "checkIsValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest.checkIsValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, block, name, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

## Relationships

- gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehiclesList - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehiclesList - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehiclesList.hasVehiclesList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehiclesList - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehiclesList.VehicleData (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehiclesList - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehiclesList.getVehiclesData (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehiclesList - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehiclesList._getVehiclesDescrsList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehiclesList - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehiclesList._sortKey (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehiclesList - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehiclesList.getVehiclesListTitle (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins - **IMPORTS** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList (Runtime module namespace reference)