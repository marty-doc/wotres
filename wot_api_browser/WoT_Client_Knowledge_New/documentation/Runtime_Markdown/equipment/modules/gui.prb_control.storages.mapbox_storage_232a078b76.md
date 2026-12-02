# gui.prb_control.storages.mapbox_storage

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.storages.mapbox_storage
- **Objects:** 33
- **Updated:** 2026-12-02 11:15:49

## Objects

### gui.prb_control.storages.mapbox_storage

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/storages/mapbox_storage.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IMapboxController", 
    "MapboxStorage", 
    "SessionStorage", 
    "dependency"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.storages.mapbox_storage.IMapboxController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.storages.mapbox_storage.IMapboxController.addProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.IMapboxController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### gui.prb_control.storages.mapbox_storage.IMapboxController.addVisitedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.storages.mapbox_storage.IMapboxController.forceUpdateProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.storages.mapbox_storage.IMapboxController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.storages.mapbox_storage.IMapboxController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.IMapboxController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Resources and Configuration

### gui.prb_control.storages.mapbox_storage.IMapboxController.getPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.prb_control.storages.mapbox_storage.IMapboxController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.prb_control.storages.mapbox_storage.IMapboxController.getProgressionRestartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.prb_control.storages.mapbox_storage.IMapboxController.getUnseenItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.storages.mapbox_storage.IMapboxController.handleSurveyCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, surveyData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.storages.mapbox_storage.IMapboxController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.storages.mapbox_storage.IMapboxController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.storages.mapbox_storage.IMapboxController.isMapVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.storages.mapbox_storage.IMapboxController.isMapboxMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.IMapboxController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### gui.prb_control.storages.mapbox_storage.IMapboxController.isMapboxPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.storages.mapbox_storage.IMapboxController.removeProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.IMapboxController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### gui.prb_control.storages.mapbox_storage.IMapboxController.selectMapboxBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.prb_control.storages.mapbox_storage.IMapboxController.setPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, numBattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.prb_control.storages.mapbox_storage.IMapboxController.showMapboxInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.storages.mapbox_storage.IMapboxController.showSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.storages.mapbox_storage.IMapboxController.surveyManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.storages.mapbox_storage.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.storages.mapbox_storage.MapboxStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_MapboxStorage__mapboxCtrl", 
    "_determineSelection", 
    "isModeSelected"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.SessionStorage"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.storages.mapbox_storage.MapboxStorage._determineSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.MapboxStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.mapbox_storage.MapboxStorage.isModeSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.MapboxStorage"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.storages.mapbox_storage.SessionStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_GUI_TYPE", 
    "_determineSelection", 
    "_isSelected", 
    "clear", 
    "isModeSelected", 
    "onAvatarBecomePlayer", 
    "release", 
    "suspend"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.LocalStorage"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.storages.mapbox_storage.SessionStorage._determineSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.SessionStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.mapbox_storage.SessionStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.SessionStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.mapbox_storage.SessionStorage.isModeSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.SessionStorage"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.storages.mapbox_storage.SessionStorage.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.SessionStorage"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.storages.mapbox_storage.SessionStorage.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.SessionStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.mapbox_storage.SessionStorage.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.mapbox_storage.SessionStorage"
}

**Additional Topics:** User Interface

## Relationships

- gui.prb_control.storages.mapbox_storage - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.storages.mapbox_storage.IMapboxController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.storages.mapbox_storage.IMapboxController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.prb_control.storages.mapbox_storage.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.prb_control.storages.mapbox_storage.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.prb_control.storages.mapbox_storage.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.prb_control.storages.mapbox_storage.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.prb_control.storages.mapbox_storage.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.prb_control.storages.mapbox_storage.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.prb_control.storages.mapbox_storage.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.prb_control.storages.mapbox_storage.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.prb_control.storages.mapbox_storage.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.prb_control.storages.mapbox_storage.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.prb_control.storages.mapbox_storage.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.prb_control.storages.mapbox_storage.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.IMapboxController.isEnabled (Runtime class dictionary)
- gui.prb_control.storages.mapbox_storage.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.prb_control.storages.mapbox_storage.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.prb_control.storages.mapbox_storage.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.prb_control.storages.mapbox_storage.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.IMapboxController.isActive (Runtime class dictionary)
- gui.prb_control.storages.mapbox_storage.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.prb_control.storages.mapbox_storage.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.prb_control.storages.mapbox_storage.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.IMapboxController.showSurvey (Runtime class dictionary)
- gui.prb_control.storages.mapbox_storage.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.prb_control.storages.mapbox_storage.IMapboxController - **DECLARES_PROPERTY** -> gui.prb_control.storages.mapbox_storage.IMapboxController.surveyManager (Runtime property descriptor)
- gui.prb_control.storages.mapbox_storage.MapboxStorage - **INHERITS** -> gui.prb_control.storages.local_storage.SessionStorage (Runtime class __bases__)
- gui.prb_control.storages.mapbox_storage.MapboxStorage - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.MapboxStorage.isModeSelected (Runtime class dictionary)
- gui.prb_control.storages.mapbox_storage.MapboxStorage - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.MapboxStorage._determineSelection (Runtime class dictionary)
- gui.prb_control.storages.mapbox_storage.SessionStorage - **INHERITS** -> gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)
- gui.prb_control.storages.mapbox_storage.SessionStorage - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.SessionStorage.isModeSelected (Runtime class dictionary)
- gui.prb_control.storages.mapbox_storage.SessionStorage - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.SessionStorage.suspend (Runtime class dictionary)
- gui.prb_control.storages.mapbox_storage.SessionStorage - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.SessionStorage.clear (Runtime class dictionary)
- gui.prb_control.storages.mapbox_storage.SessionStorage - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.SessionStorage._determineSelection (Runtime class dictionary)
- gui.prb_control.storages.mapbox_storage.SessionStorage - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.SessionStorage.onAvatarBecomePlayer (Runtime class dictionary)
- gui.prb_control.storages.mapbox_storage.SessionStorage - **DECLARES_METHOD** -> gui.prb_control.storages.mapbox_storage.SessionStorage.release (Runtime class dictionary)