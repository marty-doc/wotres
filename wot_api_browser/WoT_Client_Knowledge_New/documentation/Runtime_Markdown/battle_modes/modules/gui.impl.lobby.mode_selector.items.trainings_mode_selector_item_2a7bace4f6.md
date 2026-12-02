# gui.impl.lobby.mode_selector.items.trainings_mode_selector_item

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.lobby.mode_selector.items.trainings_mode_selector_item
- **Objects:** 21
- **Updated:** 2026-12-02 11:12:41

## Objects

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/mode_selector/items/trainings_mode_selector_item.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ModeSelectorLegacyItem", 
    "R", 
    "TrainingListRequester", 
    "TrainingsModeSelectorItem", 
    "backport"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_getIsNew", 
    "_legacySelectorItem", 
    "_onInitializing", 
    "getFactory", 
    "isSelectable", 
    "isVisible", 
    "modeName"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem._getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem.getFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem.isSelectable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem.isVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem.modeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "UPDATE_LIST_TIMEOUT", 
    "_TrainingListRequester__pe_onPrebattlesListReceived", 
    "_TrainingListRequester__request", 
    "_TrainingListRequester__setTimeout", 
    "request", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.requester.IPrbListRequester"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester._TrainingListRequester__pe_onPrebattlesListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType, count, prebattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester._TrainingListRequester__request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester._TrainingListRequester__setTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_TrainingsModeSelectorItem__requester", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onDisposing", 
    "_onInitializing", 
    "_onListReceived"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem._onDisposing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem._onListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem.modeName (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem.getFactory (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem._getIsNew (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem.isSelectable (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem.isVisible (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester - **INHERITS** -> gui.prb_control.entities.base.requester.IPrbListRequester (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester._TrainingListRequester__request (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester._TrainingListRequester__pe_onPrebattlesListReceived (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester.start (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester.stop (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester.request (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester._TrainingListRequester__setTimeout (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem._onListReceived (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem._onInitializing (Runtime class dictionary)