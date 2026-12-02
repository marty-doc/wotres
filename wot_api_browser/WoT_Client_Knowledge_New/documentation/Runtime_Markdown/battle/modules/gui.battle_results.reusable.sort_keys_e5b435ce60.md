# gui.battle_results.reusable.sort_keys

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.reusable.sort_keys
- **Objects:** 16
- **Updated:** 2026-12-02 11:04:41

## Objects

### gui.battle_results.reusable.sort_keys

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/reusable/sort_keys.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AchievementSortKey", 
    "RankedVehicleXpSortKey", 
    "SortKey", 
    "TeamItemSortKey", 
    "Vehicle", 
    "VehicleInfoSortKey", 
    "VehicleXpSortKey", 
    "_VehicleSortKey", 
    "placeSortKey"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.sort_keys.AchievementSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_cmp", 
    "achievement"
  ], 
  "bases": [
    "gui.shared.sort_key.SortKey"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.reusable.sort_keys.AchievementSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.sort_keys.AchievementSortKey"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.reusable.sort_keys.RankedVehicleXpSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.battle_results.reusable.sort_keys._VehicleSortKey"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.sort_keys.RankedVehicleXpSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.sort_keys.RankedVehicleXpSortKey"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.sort_keys.SortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.sort_keys.SortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.sort_keys.SortKey"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.sort_keys.TeamItemSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.battle_results.reusable.sort_keys._VehicleSortKey"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.sort_keys.TeamItemSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.sort_keys.TeamItemSortKey"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.sort_keys.VehicleInfoSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.battle_results.reusable.sort_keys._VehicleSortKey"
  ]
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.sort_keys.VehicleInfoSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.sort_keys.VehicleInfoSortKey"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.sort_keys.VehicleXpSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.battle_results.reusable.sort_keys._VehicleSortKey"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.sort_keys.VehicleXpSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.sort_keys.VehicleXpSortKey"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.sort_keys._VehicleSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_cmp", 
    "info"
  ], 
  "bases": [
    "gui.shared.sort_key.SortKey"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.sort_keys._VehicleSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.sort_keys._VehicleSortKey"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.sort_keys.placeSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.battle_results.reusable.sort_keys.VehicleXpSortKey - **INHERITS** -> gui.battle_results.reusable.sort_keys._VehicleSortKey (Runtime class __bases__)
- gui.battle_results.reusable.sort_keys.VehicleXpSortKey - **DECLARES_METHOD** -> gui.battle_results.reusable.sort_keys.VehicleXpSortKey._cmp (Runtime class dictionary)
- gui.battle_results.reusable.sort_keys.AchievementSortKey - **INHERITS** -> gui.shared.sort_key.SortKey (Runtime class __bases__)
- gui.battle_results.reusable.sort_keys.AchievementSortKey - **DECLARES_METHOD** -> gui.battle_results.reusable.sort_keys.AchievementSortKey._cmp (Runtime class dictionary)
- gui.battle_results.reusable.sort_keys._VehicleSortKey - **INHERITS** -> gui.shared.sort_key.SortKey (Runtime class __bases__)
- gui.battle_results.reusable.sort_keys._VehicleSortKey - **DECLARES_METHOD** -> gui.battle_results.reusable.sort_keys._VehicleSortKey._cmp (Runtime class dictionary)
- gui.battle_results.reusable.sort_keys.SortKey - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.sort_keys.SortKey - **DECLARES_METHOD** -> gui.battle_results.reusable.sort_keys.SortKey._cmp (Runtime class dictionary)
- gui.battle_results.reusable.sort_keys - **IMPORTS** -> gui.shared.gui_items.Vehicle (Runtime module namespace reference)
- gui.battle_results.reusable.sort_keys.TeamItemSortKey - **INHERITS** -> gui.battle_results.reusable.sort_keys._VehicleSortKey (Runtime class __bases__)
- gui.battle_results.reusable.sort_keys.TeamItemSortKey - **DECLARES_METHOD** -> gui.battle_results.reusable.sort_keys.TeamItemSortKey._cmp (Runtime class dictionary)
- gui.battle_results.reusable.sort_keys.RankedVehicleXpSortKey - **INHERITS** -> gui.battle_results.reusable.sort_keys._VehicleSortKey (Runtime class __bases__)
- gui.battle_results.reusable.sort_keys.RankedVehicleXpSortKey - **DECLARES_METHOD** -> gui.battle_results.reusable.sort_keys.RankedVehicleXpSortKey._cmp (Runtime class dictionary)
- gui.battle_results.reusable.sort_keys.VehicleInfoSortKey - **INHERITS** -> gui.battle_results.reusable.sort_keys._VehicleSortKey (Runtime class __bases__)
- gui.battle_results.reusable.sort_keys.VehicleInfoSortKey - **DECLARES_METHOD** -> gui.battle_results.reusable.sort_keys.VehicleInfoSortKey._cmp (Runtime class dictionary)