# advent_calendar.gui.impl.lobby.feature.markers.marker_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/advent_calendar.gui.impl.lobby.feature.markers.marker_view
- **Objects:** 67
- **Updated:** 2026-12-02 10:57:20

## Objects

### advent_calendar.gui.impl.lobby.feature.markers.marker_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/markers/marker_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "DoorState", 
    "HangarMarkerView", 
    "IAdventCalendarController", 
    "MarkerView", 
    "MarkerViewModel", 
    "R", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "getDoorState"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.DoorState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CLOSED", 
    "EXPIRED", 
    "OPENED", 
    "READY_TO_OPEN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.DoorState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.DoorState"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_HangarMarkerView__ACTIVE_WINDOW_STATUSES", 
    "_HangarMarkerView__ALIASES_WITHOUT_MARKERS", 
    "_HangarMarkerView__LAYERS_WITHOUT_MARKERS", 
    "_HangarMarkerView__UPDATING_WINDOW_STATUSES", 
    "_HangarMarkerView__guiLoader", 
    "_HangarMarkerView__onWindowStatusChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canShowMarkers", 
    "_createStatesObserver", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_setMarkerVisible", 
    "_updateMarker", 
    "_updateMarkerVisibility", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._HangarMarkerView__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView"
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._canShowMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._createStatesObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._setMarkerVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._updateMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._updateMarkerVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Hangar and Garage, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "awaitDoorOpenQuestCompletion", 
    "completedAwardsQuests", 
    "config", 
    "getAdventCalendarGroupedQuestsRewards", 
    "getCurrentDayNumber", 
    "getCurrentTime", 
    "getDoorOpenQuestName", 
    "getDoorOpenTimeUI", 
    "getDoorOpenTokenName", 
    "getQuestByDayId", 
    "getRewardsLootBox", 
    "isActive", 
    "isAvailable", 
    "isAvailableAndActivePhase", 
    "isAvailableAndPostActivePhase", 
    "isDoorOpened", 
    "isEnabled", 
    "isFirstEventDay", 
    "isInActivePhase", 
    "isInPostActivePhase", 
    "lootBoxesTooltipConfig", 
    "onConfigChanged", 
    "onDoorOpened", 
    "onDoorsStateChanged", 
    "onLootBoxesConfigChanged", 
    "postEventEndDate", 
    "postEventStartDate", 
    "progressionQuestMayBeCompleted", 
    "progressionRewardQuestsOrdered", 
    "startDate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.awaitDoorOpenQuestCompletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.completedAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Resources and Configuration

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getCurrentDayNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getCurrentTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getDoorOpenQuestName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getDoorOpenTimeUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getDoorOpenTokenName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getQuestByDayId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getRewardsLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isAvailableAndActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isAvailableAndPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isDoorOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isFirstEventDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isInActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isInPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.lootBoxesTooltipConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Resources and Configuration

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.postEventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.postEventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.progressionQuestMayBeCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.progressionRewardQuestsOrdered

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.startDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_adventController", 
    "_getAvailableDoorsToOpenAmount", 
    "_getEvents", 
    "_isAnimationEnabled", 
    "_isVisible", 
    "_updateMarker", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.common.hangar_marker_view.HangarMarkerView"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView._getAvailableDoorsToOpenAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView._isAnimationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView"
}

**Additional Topics:** Animation, Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doorsToOpenAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView._updateMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getAvailableDoorsAmount", 
    "getIsAnimationEnabled", 
    "getIsPostEvent", 
    "getIsVisible", 
    "setAvailableDoorsAmount", 
    "setIsAnimationEnabled", 
    "setIsPostEvent", 
    "setIsVisible"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.getAvailableDoorsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.getIsAnimationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.getIsPostEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.getIsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.setAvailableDoorsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.setIsAnimationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.setIsPostEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.setIsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Battle Interface and HUD, Resources and Configuration

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD, Resources and Configuration

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.getDoorState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

## Relationships

- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.config (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView - **INHERITS** -> gui.impl.lobby.common.hangar_marker_view.HangarMarkerView (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView._getAvailableDoorsToOpenAmount (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView._isAnimationEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView.viewModel (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView._getEvents (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView._isVisible (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView._updateMarker (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._finalize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView.viewModel (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._HangarMarkerView__onWindowStatusChanged (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._canShowMarkers (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._getEvents (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._createStatesObserver (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._updateMarkerVisibility (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._onLoading (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._setMarkerVisible (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._updateMarker (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings.layoutID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings.clear (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings.flags (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings.proxy (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings.model (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.DoorState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.DoorState - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.DoorState._member_type_ (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.getIsAnimationEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.setIsPostEvent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.getAvailableDoorsAmount (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.setAvailableDoorsAmount (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.getIsPostEvent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.setIsVisible (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.setIsAnimationEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.getIsVisible (Runtime class dictionary)