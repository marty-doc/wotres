# gui.impl.lobby.maps_training.maps_training_client_settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.lobby.maps_training.maps_training_client_settings
- **Objects:** 6
- **Updated:** 2026-12-02 11:12:34

## Objects

### gui.impl.lobby.maps_training.maps_training_client_settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/maps_training/maps_training_client_settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "MapsTrainingClientSettings", 
    "Settings", 
    "_INCOMPLETE_FILTER_KEY"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "load", 
    "resetSessionFilters", 
    "save"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings.resetSessionFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_client_settings._INCOMPLETE_FILTER_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

incompleteFilter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

## Relationships

- gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings.load (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings.resetSessionFilters (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings.save (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_client_settings - **IMPORTS** -> Settings (Runtime module namespace reference)