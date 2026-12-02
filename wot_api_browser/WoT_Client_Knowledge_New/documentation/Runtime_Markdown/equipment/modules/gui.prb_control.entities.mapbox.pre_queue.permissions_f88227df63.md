# gui.prb_control.entities.mapbox.pre_queue.permissions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.mapbox.pre_queue.permissions
- **Objects:** 28
- **Updated:** 2026-12-02 11:15:25

## Objects

### gui.prb_control.entities.mapbox.pre_queue.permissions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/mapbox/pre_queue/permissions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IMapboxController", 
    "MapboxPermissions", 
    "PreQueuePermissions", 
    "dependency"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController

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

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.addProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.addVisitedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.forceUpdateProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.getPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.getProgressionRestartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.getUnseenItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.handleSurveyCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, surveyData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.isMapVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.isMapboxMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.isMapboxPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.removeProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.selectMapboxBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.setPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, numBattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.showMapboxInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.showSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.surveyManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.mapbox.pre_queue.permissions.MapboxPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_MapboxPermissions__mapboxController", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### gui.prb_control.entities.mapbox.pre_queue.permissions.MapboxPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.permissions.MapboxPermissions"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### gui.prb_control.entities.mapbox.pre_queue.permissions.PreQueuePermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "canChangeVehicle", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.permissions.IPrbPermissions"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### gui.prb_control.entities.mapbox.pre_queue.permissions.PreQueuePermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.permissions.PreQueuePermissions"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### gui.prb_control.entities.mapbox.pre_queue.permissions.PreQueuePermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.permissions.PreQueuePermissions"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

## Relationships

- gui.prb_control.entities.mapbox.pre_queue.permissions - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.isEnabled (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.isActive (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.showSurvey (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.pre_queue.permissions.IMapboxController.surveyManager (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.permissions.MapboxPermissions - **INHERITS** -> gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.permissions.MapboxPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.permissions.MapboxPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.permissions.PreQueuePermissions - **INHERITS** -> gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.permissions.PreQueuePermissions - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.permissions.PreQueuePermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.permissions.PreQueuePermissions - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.permissions.PreQueuePermissions.canCreateSquad (Runtime class dictionary)