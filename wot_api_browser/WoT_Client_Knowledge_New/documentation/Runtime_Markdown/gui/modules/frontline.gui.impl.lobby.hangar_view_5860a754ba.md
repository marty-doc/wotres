# frontline.gui.impl.lobby.hangar_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.impl.lobby.hangar_view
- **Objects:** 350
- **Updated:** 2026-12-02 10:59:12

## Objects

### frontline.gui.impl.lobby.hangar_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/impl/lobby/hangar_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 68, 
  "attribute_names": [
    "AccountStyles", 
    "AlertPresenter", 
    "BattleCarouselFilter", 
    "ClientSelectableCameraObject", 
    "CommonSoundSpaceSettings", 
    "CrewPresenter", 
    "EPIC_SOUND", 
    "EVENT_BUS_SCOPE", 
    "FLVehicleInventoryPresenter", 
    "FLVehiclesStatisticsPresenter", 
    "FrontlineHangar", 
    "FrontlineHangarAliases", 
    "FrontlineHangarWindow", 
    "FrontlineLoadoutPresenter", 
    "HANGAR_KEY_BINDINGS", 
    "HANGAR_LOADING_STATE", 
    "HANGAR_VIEW_SETTINGS", 
    "HangarSelectableLogic", 
    "HangarSettingsModel", 
    "HangarSoundStates", 
    "HangarVehicleParamsPresenter", 
    "HeroTankPresenter", 
    "IRoutableView", 
    "IStatisticsCollector", 
    "KeyBindingsModel", 
    "LevelReservesTooltip", 
    "MainMenuPresenter", 
    "ManageableVehiclePlaylistsPresenter", 
    "Milestones", 
    "OptionalDevicesAssistantPresenter", 
    "PetObjectTooltipPresenter", 
    "R", 
    "REQ_CRITERIA", 
    "RandomHangarBlur", 
    "RouterModel", 
    "SettingsPresenter", 
    "SpaceInteractionPresenter", 
    "SubstateRouter", 
    "TeaserPresenter", 
    "VehicleFiltersDataProvider", 
    "VehicleMenuPresenter", 
    "VehiclePlaylistsPresenter", 
    "VehiclesFilterComponent", 
    "VehiclesInfoPresenter", 
    "ViewComponent", 
    "ViewKey", 
    "WindowFlags", 
    "WindowImpl", 
    "_createFrontlineCriteria", 
    "absolute_import", 
    "app_getter", 
    "dependency", 
    "events", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_eventBus", 
    "g_playerEvents", 
    "getLobbyStateMachine", 
    "getMenuItems", 
    "nextTick", 
    "showLobbyMenu", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.AlertPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_AlertPresenter__epicController", 
    "_AlertPresenter__itemsCache", 
    "_AlertPresenter__onClick", 
    "_AlertPresenter__onFightButtonUpdateEventHandler", 
    "_AlertPresenter__onInventoryUpdate", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "_onPrimeTimeStatusUpdated", 
    "_updateModel", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.AlertPresenter._AlertPresenter__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.AlertPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.AlertPresenter._AlertPresenter__onFightButtonUpdateEventHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.AlertPresenter"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.AlertPresenter._AlertPresenter__onInventoryUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.AlertPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.AlertPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.AlertPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.AlertPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.AlertPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.AlertPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.AlertPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.AlertPresenter._onPrimeTimeStatusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.AlertPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.AlertPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.AlertPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.AlertPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.AlertPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.BattleCarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattleCarouselFilter__epicController", 
    "_BattleCarouselFilter__vehiclePlaylistsCtrl", 
    "_setCriteriaGroups"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CarouselFilter"
  ]
}

**Additional Topics:** Hangar and Garage, Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "allCameraObjects", 
    "deselectAll", 
    "hangarSpace", 
    "onDeselect", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onSelect", 
    "setState", 
    "state", 
    "switchCamera"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.deselectAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.onDeselect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.onSelect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.switchCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CommonSoundSpaceSettings(name, entranceStates, exitStates, persistentSounds, stoppableSounds, priorities, autoStart, enterEvent, exitEvent, parentSpace)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "autoStart", 
    "enterEvent", 
    "entranceStates", 
    "exitEvent", 
    "exitStates", 
    "name", 
    "parentSpace", 
    "persistentSounds", 
    "priorities", 
    "stoppableSounds"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CommonSoundSpaceSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.autoStart

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.enterEvent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.entranceStates

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.exitEvent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.exitStates

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.parentSpace

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.persistentSounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.priorities

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.stoppableSounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### frontline.gui.impl.lobby.hangar_view.CrewPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "_CrewPresenter__addBonusSkills", 
    "_CrewPresenter__addMajorSkills", 
    "_CrewPresenter__addPerkModel", 
    "_CrewPresenter__addSkills", 
    "_CrewPresenter__buildConfirmationMessage", 
    "_CrewPresenter__calcOptDeviceBonuses", 
    "_CrewPresenter__calcVehicleBonusDetails", 
    "_CrewPresenter__calcVehicleBooster", 
    "_CrewPresenter__createVehicleBonusDetail", 
    "_CrewPresenter__findLessMasteredTman", 
    "_CrewPresenter__getIdleCrewState", 
    "_CrewPresenter__getPerkState", 
    "_CrewPresenter__getVehicleCrewBoosters", 
    "_CrewPresenter__idleCrewXPUpdated", 
    "_CrewPresenter__isTankmanTrainedForVehicle", 
    "_CrewPresenter__itemsCache", 
    "_CrewPresenter__lobbyContext", 
    "_CrewPresenter__onAccelerateCrewTrainingConfirmed", 
    "_CrewPresenter__onCacheResync", 
    "_CrewPresenter__onDogMoreInfoClick", 
    "_CrewPresenter__onOpenBarracks", 
    "_CrewPresenter__onOpenCrew", 
    "_CrewPresenter__onToggleAcceleratedTraining", 
    "_CrewPresenter__onToggleIntensiveTraining", 
    "_CrewPresenter__onVehicleChanged", 
    "_CrewPresenter__onWotPlusStatusChanged", 
    "_CrewPresenter__setBrotherhoodBonus", 
    "_CrewPresenter__setCommanderBonus", 
    "_CrewPresenter__setEquipmentsBonuses", 
    "_CrewPresenter__updateAcceleratedTraining", 
    "_CrewPresenter__updateCrewModel", 
    "_CrewPresenter__updateIntensiveTraining", 
    "_CrewPresenter__updateModel", 
    "_CrewPresenter__wotPlusCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createTankmanModel", 
    "_getCallbacks", 
    "_getCrewPanelState", 
    "_getEvents", 
    "_onConfigModelUpdated", 
    "_onLoading", 
    "appLoader", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__addBonusSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tman, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__addMajorSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tman, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__addPerkModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skill, state, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__addSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tman, skills, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__buildConfirmationMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__calcOptDeviceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__calcVehicleBonusDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__calcVehicleBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__createVehicleBonusDetail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, bonusType, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__findLessMasteredTman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__getIdleCrewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__getPerkState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (skill, tman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__getVehicleCrewBoosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__idleCrewXPUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__isTankmanTrainedForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onAccelerateCrewTrainingConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onDogMoreInfoClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onOpenBarracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onOpenCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onToggleAcceleratedTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onToggleIntensiveTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onWotPlusStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__setBrotherhoodBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__setCommanderBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__setEquipmentsBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, man, tankman, battleBoosterBonus, vehicleBonusDetails, vehicleCrewBoosterBonusDetails, optDeviceBonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__updateAcceleratedTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__updateCrewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__updateIntensiveTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._createTankmanModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tman, battleBoosterBonus, isQuickTrainingEnabled, vehicleBonusDetails, vehicleCrewBoosterBonusDetails, optDeviceBonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._getCrewPanelState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.CrewPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.EPIC_SOUND

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "BF_EB_AIRSTRIKE_ATK", 
    "BF_EB_AIRSTRIKE_DEF", 
    "BF_EB_AIR_STRIKE_WARNING", 
    "BF_EB_AIR_SUPPORT", 
    "BF_EB_ALL_ENEMIES_DESTROYED", 
    "BF_EB_BASE_CAPTURE_SIREN_SOUND", 
    "BF_EB_CLOSED_ZONE_ARTILLERY", 
    "BF_EB_ENTER_CLOSED_ZONE", 
    "BF_EB_ENTER_PROTECTION_ZONE", 
    "BF_EB_EQUIPMENT_SOUND_LIST", 
    "BF_EB_GENERAL", 
    "BF_EB_GLOBAL_MESSAGE", 
    "BF_EB_HQ_DESTROYED_ATK_OR_DEF", 
    "BF_EB_LANDING_ZONE_PROTECTION", 
    "BF_EB_MAIN_OBJECTIVES_ALL_DOWN", 
    "BF_EB_MAIN_OBJECTIVES_ONE_DESTROYED", 
    "BF_EB_MAIN_OBJECTIVES_ONLY_ONE_LEFT", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_ATK", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_DEF", 
    "BF_EB_NEW_OBJECTIVE", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_ATK", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_DEF", 
    "BF_EB_RANK_UP", 
    "BF_EB_RECOVERY_CANCELED", 
    "BF_EB_RECOVERY_REQUESTED", 
    "BF_EB_RECOVERY_SUCCESSFUL", 
    "BF_EB_REINFORCEMENTS_ARRIVED", 
    "BF_EB_REINFORCEMENTS_CEASED", 
    "BF_EB_RETREAT_SUCCESSFUL", 
    "BF_EB_SPECIFIC_TIME", 
    "BF_EB_START_BATTLE", 
    "BF_EB_STOP_TICKING", 
    "BF_EB_TIME_OUT", 
    "BF_EB_VO_MESSAGES", 
    "BF_EB_WPN_ZONE_PROTECTION", 
    "BF_EB_ZONE_CAPTURED_ATK", 
    "BF_EB_ZONE_CAPTURED_DEF", 
    "BF_EB_ZONE_CONTESTED_ATK", 
    "BF_EB_ZONE_CONTESTED_DEF", 
    "EB_ABILITY_MINEFIELD_APPLY", 
    "EB_ABILITY_MINEFIELD_BLOCK", 
    "EB_ABILITY_MINEFIELD_HITS_TARGET", 
    "EB_ABILITY_RENOVATION_COMPLETED", 
    "EB_ABILITY_STEALTH_START", 
    "EB_ABILITY_STEALTH_STOP", 
    "EB_READY_FOR_DEPLOYMENT", 
    "EB_TANKS_UNLOCKED", 
    "EB_UI_ADD_TIME_EMERGENCE", 
    "EB_UI_CANNON_DESTRUCTION_CROSS", 
    "EB_UI_CANNON_DESTRUCTION_DISAPPEARANCE", 
    "EB_UI_CANNON_DESTRUCTION_EMERGENCE", 
    "EB_UI_REPPAIR_POINT_COMPLETED", 
    "EB_UI_REPPAIR_POINT_PROGRESS", 
    "EB_UI_REPPAIR_POINT_PROGRESS_STOP", 
    "EB_VO_RESERVE_UNLOCKED", 
    "EB_VO_RESERVE_UPGRADED", 
    "EB_VO_TANKS_UNLOCKED", 
    "EPIC_MSG_SOUNDS_ENABLED", 
    "EQUIPMENT_ACTIVATED", 
    "GAMEMODE_DEFAULT", 
    "GAMEMODE_GROUP", 
    "GAMEMODE_STATE", 
    "GUI_MAIN_AWARD", 
    "GUI_REWARD_SCREEN", 
    "HANGAR", 
    "PROGRESS_PAGE_ENTER", 
    "PROGRESS_PAGE_EXIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.FLVehicleInventoryPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsBpEntityValid", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_inventory_presenter.VehicleInventoryPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.FLVehicleInventoryPresenter._getIsBpEntityValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FLVehicleInventoryPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.FLVehicleInventoryPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FLVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.FLVehiclesStatisticsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getDailyXPFactor", 
    "_getMaxBpScore"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.FLVehiclesStatisticsPresenter._getDailyXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FLVehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.FLVehiclesStatisticsPresenter._getMaxBpScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FLVehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.FrontlineHangar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_FrontlineHangar__app", 
    "_FrontlineHangar__escapeHandler", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getChildComponents", 
    "_initialize", 
    "_onLoading", 
    "_onShown", 
    "_subscribe", 
    "_unsubscribe", 
    "blur", 
    "createToolTipContent", 
    "getRouterModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.FrontlineHangar._FrontlineHangar__app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineHangar"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.FrontlineHangar._FrontlineHangar__escapeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineHangar"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.FrontlineHangar._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineHangar"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.FrontlineHangar._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineHangar"
}

### frontline.gui.impl.lobby.hangar_view.FrontlineHangar._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineHangar"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.FrontlineHangar._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineHangar"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.FrontlineHangar._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineHangar"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.FrontlineHangar._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineHangar"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.FrontlineHangar._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineHangar"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.FrontlineHangar.blur

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineHangar"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.FrontlineHangar.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineHangar"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.FrontlineHangar.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineHangar"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.FrontlineHangarWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_onReady", 
    "_statsCollector"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### frontline.gui.impl.lobby.hangar_view.FrontlineHangarWindow._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineHangarWindow"
}

### frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_STATES_OBSERVER", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_appLoader", 
    "_createAmmunitionGroupsController", 
    "_getChildComponents", 
    "createToolTip"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter.LoadoutPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter._STATES_OBSERVER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter._createAmmunitionGroupsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter"
}

### frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.HANGAR_KEY_BINDINGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hangarKeyBindings

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.HANGAR_LOADING_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CONNECTED", 
    "COUNT", 
    "DISCONNECTED", 
    "FINISH_LOADING_SPACE", 
    "FINISH_LOADING_TUTORIAL", 
    "FINISH_LOADING_VEHICLE", 
    "HANGAR_READY", 
    "HANGAR_UI_READY", 
    "LOGIN", 
    "QUESTS_SYNC", 
    "SHOW_GUI", 
    "START_LOADING_SPACE", 
    "START_LOADING_TUTORIAL", 
    "START_LOADING_VEHICLE", 
    "TRAINING_UI_READY", 
    "USER_SERVER_SETTINGS_SYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.HangarSettingsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "allVehicles", 
    "getAllVehiclesType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### frontline.gui.impl.lobby.hangar_view.HangarSettingsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarSettingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### frontline.gui.impl.lobby.hangar_view.HangarSettingsModel.allVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarSettingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### frontline.gui.impl.lobby.hangar_view.HangarSettingsModel.getAllVehiclesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarSettingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### frontline.gui.impl.lobby.hangar_view.HangarSoundStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ALL_VEHICLES_OFF", 
    "ALL_VEHICLES_ON", 
    "PLACE", 
    "PLACE_GARAGE", 
    "SPACE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.HangarSoundStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarSoundStates"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_HangarVehicleParamsPresenter__loadoutController", 
    "_HangarVehicleParamsPresenter__onInteractorUpdated", 
    "_HangarVehicleParamsPresenter__onItemUpdated", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getAdvancedParamTooltip", 
    "_getComparator", 
    "_getDefaultVehicle", 
    "_getEvents", 
    "_getVehicle", 
    "_isAdditionalValueEnabled", 
    "_isExtraParamEnabled", 
    "updateModel"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter"
  ]
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onInteractorUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onItemUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._getAdvancedParamTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._getComparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._getDefaultVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Events and Handlers, Vehicles

### frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._isAdditionalValueEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._isExtraParamEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter.updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.hangar_view.HeroTankPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_HeroTankPresenter__clearMarkers", 
    "_HeroTankPresenter__fillHeroTank", 
    "_HeroTankPresenter__getCorrectedMarkerPosition", 
    "_HeroTankPresenter__itemsCache", 
    "_HeroTankPresenter__onCacheResync", 
    "_HeroTankPresenter__space", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._HeroTankPresenter__clearMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Battle Interface and HUD, Vehicles

### frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._HeroTankPresenter__fillHeroTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._HeroTankPresenter__getCorrectedMarkerPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Battle Interface and HUD, Vehicles

### frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._HeroTankPresenter__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HeroTankPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.HeroTankPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HeroTankPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.IRoutableView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRouterModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.IRoutableView.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.IRoutableView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.IStatisticsCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "fini", 
    "getSessionData", 
    "getStatistics", 
    "init", 
    "needCollectSessionData", 
    "needCollectSystemData", 
    "noteHangarLoadingState", 
    "noteLastArenaData", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.getSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.needCollectSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.needCollectSystemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.noteHangarLoadingState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.noteLastArenaData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.update

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.KeyBindingsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getVehicleMenuType", 
    "vehicleMenu"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.KeyBindingsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.KeyBindingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.KeyBindingsModel.getVehicleMenuType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.KeyBindingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.KeyBindingsModel.vehicleMenu

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.KeyBindingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.LevelReservesTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_LevelReservesTooltip__epicController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.LevelReservesTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.LevelReservesTooltip"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.LevelReservesTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.LevelReservesTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.Milestones

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "CLIENT_LOADING", 
    "CONNECTION", 
    "DISCOUNTS", 
    "DOSSIER", 
    "ENTER", 
    "HANGAR_READY", 
    "HANGAR_SPACE", 
    "HANGAR_SPACE_VEHICLE", 
    "HANGAR_UI_READY", 
    "INVENTORY", 
    "LOAD_CONTENT", 
    "ONBOARDING_ENQUEUED", 
    "PLAYER_DATA", 
    "RECYCLE_BIN", 
    "SAVING_PDC", 
    "SHOP", 
    "SYNCHRONIZE", 
    "UPDATE_VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "gui.game_loading.resources.consts.EnumWithValues"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.Milestones._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.Milestones"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_OptionalDevicesAssistantPresenter__onConfigModelUpdated", 
    "_OptionalDevicesAssistantPresenter__onEquipEntered", 
    "_OptionalDevicesAssistantPresenter__onVehicleChanged", 
    "_OptionalDevicesAssistantPresenter__validateWotPlusOptDeviseAssistance", 
    "_STATES_OBSERVER", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createOptionalDevicesAssistantPanel", 
    "_finalize", 
    "_getEvents", 
    "_removeOptionalDevicesAssistantPanel", 
    "_wotPlusController", 
    "createToolTipContent", 
    "prepare", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onEquipEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__validateWotPlusOptDeviseAssistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userHasSubscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._STATES_OBSERVER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._createOptionalDevicesAssistantPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._removeOptionalDevicesAssistantPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_PetObjectTooltipPresenter__getTooltipToShow", 
    "_PetObjectTooltipPresenter__onHoverInEvent", 
    "_PetObjectTooltipPresenter__onHoverOutEvent", 
    "_PetObjectTooltipPresenter__petController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getListeners", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter._PetObjectTooltipPresenter__getTooltipToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hoveredObj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverInEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverOutEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.RandomHangarBlur

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_RandomHangarBlur__blurCtrl", 
    "_RandomHangarBlur__handleSpaceChange", 
    "_RandomHangarBlur__hangarSpace", 
    "destroy", 
    "disable", 
    "enable", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.RandomHangarBlur._RandomHangarBlur__handleSpaceChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.RandomHangarBlur"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.RandomHangarBlur.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.RandomHangarBlur"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.RandomHangarBlur.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.RandomHangarBlur"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.RandomHangarBlur.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.RandomHangarBlur"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.RandomHangarBlur.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.RandomHangarBlur"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.RouterModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getParams", 
    "getRoute", 
    "navigateBack", 
    "navigateTo", 
    "setParams", 
    "setRoute"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.RouterModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.RouterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.RouterModel.getParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.RouterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.RouterModel.getRoute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.RouterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.RouterModel.setParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.RouterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.RouterModel.setRoute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.RouterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.SubstateRouter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "fini", 
    "init", 
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.SubstateRouter.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.SubstateRouter.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.SubstateRouter.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.SubstateRouter.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.TeaserPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_SALE_PROMO_TYPE", 
    "_TeaserPresenter__clear", 
    "_TeaserPresenter__onClick", 
    "_TeaserPresenter__onClose", 
    "_TeaserPresenter__onImageLoaded", 
    "_TeaserPresenter__onTeaserReceived", 
    "_TeaserPresenter__prepareData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_promoController", 
    "prepare", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.TeaserPresenter._TeaserPresenter__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.TeaserPresenter._TeaserPresenter__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.TeaserPresenter._TeaserPresenter__onClose

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.TeaserPresenter._TeaserPresenter__onImageLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestedTeaserID, image)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.TeaserPresenter._TeaserPresenter__onTeaserReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teaserData, showCallback, closeCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.TeaserPresenter._TeaserPresenter__prepareData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teaserData, promoCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.TeaserPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.TeaserPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.TeaserPresenter.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.TeaserPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.TeaserPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_VehicleFiltersDataProvider__convertSection", 
    "_VehicleFiltersDataProvider__convertToModel", 
    "_VehicleFiltersDataProvider__onCarouselSettingsChange", 
    "_VehicleFiltersDataProvider__onCarouselTypeChanged", 
    "_VehicleFiltersDataProvider__onResetFilter", 
    "_VehicleFiltersDataProvider__onSaveFilter", 
    "_VehicleFiltersDataProvider__settingsCore", 
    "_VehicleFiltersDataProvider__updateCarousel", 
    "_VehicleFiltersDataProvider__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_generateMappings", 
    "_getBaseSpecialSection", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionKey, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertToModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Resources and Configuration, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselTypeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onResetFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onSaveFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateCarousel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._generateMappings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._getBaseSpecialSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_VehicleMenuPresenter__hangarGuiCtrl", 
    "_VehicleMenuPresenter__hangarSpace", 
    "_VehicleMenuPresenter__initMenuEntries", 
    "_VehicleMenuPresenter__onNavigate", 
    "_VehicleMenuPresenter__onVehicleChanged", 
    "_VehicleMenuPresenter__onVehicleChanging", 
    "_VehicleMenuPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "cameraController", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__initMenuEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter.cameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_VehiclePlaylistsPresenter__closeDialog", 
    "_VehiclePlaylistsPresenter__goBack", 
    "_VehiclePlaylistsPresenter__onCreatePlaylist", 
    "_VehiclePlaylistsPresenter__onDeletePlaylist", 
    "_VehiclePlaylistsPresenter__onDirtyClean", 
    "_VehiclePlaylistsPresenter__onDirtyEditFlagChanged", 
    "_VehiclePlaylistsPresenter__onDiscardAndExit", 
    "_VehiclePlaylistsPresenter__onEnabledStatusChanged", 
    "_VehiclePlaylistsPresenter__onGoToAboutVehicle", 
    "_VehiclePlaylistsPresenter__onModifiedPlaylistDiscarded", 
    "_VehiclePlaylistsPresenter__onModifyPlaylist", 
    "_VehiclePlaylistsPresenter__onOpenDeleteConfirm", 
    "_VehiclePlaylistsPresenter__onOpenImportConfirm", 
    "_VehiclePlaylistsPresenter__onPlaylistSaved", 
    "_VehiclePlaylistsPresenter__onSavePlaylist", 
    "_VehiclePlaylistsPresenter__onSelectPlaylist", 
    "_VehiclePlaylistsPresenter__performPlaylistCreation", 
    "_VehiclePlaylistsPresenter__performPlaylistDeletion", 
    "_VehiclePlaylistsPresenter__refillModel", 
    "_VehiclePlaylistsPresenter__showDeleteConfirmDialog", 
    "_VehiclePlaylistsPresenter__showImportConfirmDialog", 
    "_VehiclePlaylistsPresenter__showParamDialog", 
    "_VehiclePlaylistsPresenter__vehiclePlaylistsCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getSelectedID", 
    "_onLoading", 
    "_setSelectedID"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__closeDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter"
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onCreatePlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDeletePlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDirtyClean

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDirtyEditFlagChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDiscardAndExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onEnabledStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onGoToAboutVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onModifiedPlaylistDiscarded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playlistStrID, playlistData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onModifyPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onOpenDeleteConfirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onOpenImportConfirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onPlaylistSaved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playlistID, playlist)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onSavePlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onSelectPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__performPlaylistCreation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__performPlaylistDeletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playlistID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__refillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showDeleteConfirmDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter"
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showImportConfirmDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter"
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showParamDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter"
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._getSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._setSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_VehiclesInfoPresenter__customizationService", 
    "_VehiclesInfoPresenter__fillVehicles", 
    "_VehiclesInfoPresenter__onUpdateVehicles", 
    "_VehiclesInfoPresenter__rentalsCtrl", 
    "_VehiclesInfoPresenter__setItem", 
    "_VehiclesInfoPresenter__setupVehicles", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_toModelItem", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._toModelItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### frontline.gui.impl.lobby.hangar_view.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent"
}

### frontline.gui.impl.lobby.hangar_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent"
}

### frontline.gui.impl.lobby.hangar_view.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent"
}

### frontline.gui.impl.lobby.hangar_view.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent"
}

### frontline.gui.impl.lobby.hangar_view.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent"
}

### frontline.gui.impl.lobby.hangar_view.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent"
}

### frontline.gui.impl.lobby.hangar_view.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent"
}

### frontline.gui.impl.lobby.hangar_view.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent"
}

### frontline.gui.impl.lobby.hangar_view.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent"
}

### frontline.gui.impl.lobby.hangar_view.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent"
}

### frontline.gui.impl.lobby.hangar_view.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent"
}

### frontline.gui.impl.lobby.hangar_view.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent"
}

### frontline.gui.impl.lobby.hangar_view.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent"
}

### frontline.gui.impl.lobby.hangar_view.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent"
}

### frontline.gui.impl.lobby.hangar_view.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent"
}

### frontline.gui.impl.lobby.hangar_view.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent"
}

### frontline.gui.impl.lobby.hangar_view.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent"
}

### frontline.gui.impl.lobby.hangar_view.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent"
}

### frontline.gui.impl.lobby.hangar_view.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent"
}

### frontline.gui.impl.lobby.hangar_view.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent"
}

### frontline.gui.impl.lobby.hangar_view.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent"
}

### frontline.gui.impl.lobby.hangar_view.ViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frontline.gui.impl.lobby.hangar_view.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### frontline.gui.impl.lobby.hangar_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.WindowImpl"
}

### frontline.gui.impl.lobby.hangar_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.WindowImpl"
}

### frontline.gui.impl.lobby.hangar_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.WindowImpl"
}

### frontline.gui.impl.lobby.hangar_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.WindowImpl"
}

### frontline.gui.impl.lobby.hangar_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.WindowImpl"
}

### frontline.gui.impl.lobby.hangar_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.WindowImpl"
}

### frontline.gui.impl.lobby.hangar_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.WindowImpl"
}

### frontline.gui.impl.lobby.hangar_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.WindowImpl"
}

### frontline.gui.impl.lobby.hangar_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.WindowImpl"
}

### frontline.gui.impl.lobby.hangar_view.app_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "appLoader"
  ], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.hangar_view.getMenuItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.hangar_view.showLobbyMenu

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

## Relationships

- frontline.gui.impl.lobby.hangar_view.SubstateRouter - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.SubstateRouter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.SubstateRouter.fini (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SubstateRouter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.SubstateRouter.onEnterState (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SubstateRouter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.SubstateRouter.isObservingState (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SubstateRouter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.SubstateRouter.init (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.IStatisticsCollector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.IStatisticsCollector - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.IStatisticsCollector - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.reset (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.IStatisticsCollector - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.getStatistics (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.IStatisticsCollector - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.stop (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.IStatisticsCollector - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.update (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.IStatisticsCollector - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.getSessionData (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.IStatisticsCollector - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.fini (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.IStatisticsCollector - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.start (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.IStatisticsCollector - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.init (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.IStatisticsCollector - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.IStatisticsCollector - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.IStatisticsCollector - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangarWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangarWindow - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.FrontlineHangarWindow._onReady (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FLVehiclesStatisticsPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.FLVehiclesStatisticsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.FLVehiclesStatisticsPresenter._getMaxBpScore (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FLVehiclesStatisticsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.FLVehiclesStatisticsPresenter._getDailyXPFactor (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onOpenDeleteConfirm (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDiscardAndExit (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showDeleteConfirmDialog (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onCreatePlaylist (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showImportConfirmDialog (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDeletePlaylist (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__performPlaylistCreation (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDirtyEditFlagChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__goBack (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onModifiedPlaylistDiscarded (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onSavePlaylist (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._getSelectedID (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onEnabledStatusChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onOpenImportConfirm (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDirtyClean (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._setSelectedID (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showParamDialog (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onGoToAboutVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onSelectPlaylist (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__closeDialog (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__refillModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__performPlaylistDeletion (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onModifyPlaylist (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onPlaylistSaved (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.LevelReservesTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.LevelReservesTooltip - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.LevelReservesTooltip._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.LevelReservesTooltip - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.LevelReservesTooltip.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.app_getter - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.HangarSoundStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.HangarSoundStates - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HangarSoundStates._member_type_ (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.IRoutableView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.IRoutableView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.IRoutableView.getRouterModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FLVehicleInventoryPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.vehicle_inventory_presenter.VehicleInventoryPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.FLVehicleInventoryPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.FLVehicleInventoryPresenter._getIsBpEntityValid (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FLVehicleInventoryPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.FLVehicleInventoryPresenter.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.WindowImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.WindowImpl._onClosed (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.WindowImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.WindowImpl._onMinimize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.WindowImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.WindowImpl.center (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.WindowImpl - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.WindowImpl.area (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.WindowImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.WindowImpl.move (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.WindowImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.WindowImpl.cascade (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.WindowImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.WindowImpl - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.WindowImpl.windowModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.WindowImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar - **INHERITS** -> gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.FrontlineHangar._FrontlineHangar__escapeHandler (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.FrontlineHangar._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.FrontlineHangar._unsubscribe (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.FrontlineHangar._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.FrontlineHangar._getChildComponents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.FrontlineHangar._FrontlineHangar__app (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.FrontlineHangar.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.FrontlineHangar._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.FrontlineHangar._subscribe (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.FrontlineHangar._onShown (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.FrontlineHangar.getRouterModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.FrontlineHangar.blur (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings._make (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.name (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ViewComponent.setEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ViewComponent._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ViewComponent._initChildren (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ViewComponent._prepareChild (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.ViewComponent.dependencies (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ViewComponent._setChild (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ViewComponent._registerChild (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ViewComponent._constructChild (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ViewComponent.prepare (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ViewComponent._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ViewComponent._prepareChildren (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ViewComponent._removeChildren (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ViewComponent._getChildComponents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ViewComponent._unregisterChild (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ViewComponent._getRoot (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.ViewComponent.dependents (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ViewComponent._getChild (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ViewComponent.isEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.loadout_presenter.LoadoutPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter._STATES_OBSERVER (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter.createToolTip (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter._getChildComponents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter._createAmmunitionGroupsController (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._STATES_OBSERVER (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter.prepare (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onVehicleChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._createOptionalDevicesAssistantPanel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onConfigModelUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onEquipEntered (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._removeOptionalDevicesAssistantPanel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__validateWotPlusOptDeviseAssistance (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject - **INHERITS** -> ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.state (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.setState (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter - **INHERITS** -> gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._isAdditionalValueEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._getVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._getComparator (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onItemUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onInteractorUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter.updateModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._getDefaultVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._isExtraParamEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._getAdvancedParamTooltip (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._toModelItem (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HeroTankPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.HeroTankPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._getListeners (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HeroTankPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HeroTankPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HeroTankPresenter - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.HeroTankPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.HeroTankPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._HeroTankPresenter__onCacheResync (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HeroTankPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HeroTankPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._HeroTankPresenter__clearMarkers (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HeroTankPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._HeroTankPresenter__getCorrectedMarkerPosition (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HeroTankPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._HeroTankPresenter__fillHeroTank (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.KeyBindingsModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.KeyBindingsModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.KeyBindingsModel.getVehicleMenuType (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.KeyBindingsModel - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.KeyBindingsModel.vehicleMenu (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.KeyBindingsModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.KeyBindingsModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.EPIC_SOUND - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.TeaserPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.TeaserPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.TeaserPresenter._TeaserPresenter__onTeaserReceived (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.TeaserPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.TeaserPresenter._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.TeaserPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.TeaserPresenter.prepare (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.TeaserPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.TeaserPresenter._TeaserPresenter__onImageLoaded (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.TeaserPresenter - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.TeaserPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.TeaserPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.TeaserPresenter._TeaserPresenter__clear (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.TeaserPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.TeaserPresenter._TeaserPresenter__onClose (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.TeaserPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.TeaserPresenter._TeaserPresenter__prepareData (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.TeaserPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.TeaserPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.TeaserPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.TeaserPresenter._TeaserPresenter__onClick (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HANGAR_LOADING_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter.cameraController (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__onNavigate (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__updateModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanging (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__initMenuEntries (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- frontline.gui.impl.lobby.hangar_view.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter._getListeners (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter.createToolTip (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter._PetObjectTooltipPresenter__getTooltipToShow (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverInEvent (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverOutEvent (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.AlertPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.AlertPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.AlertPresenter._AlertPresenter__onClick (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.AlertPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.AlertPresenter._getListeners (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.AlertPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.AlertPresenter._AlertPresenter__onInventoryUpdate (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.AlertPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.AlertPresenter._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.AlertPresenter - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.AlertPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.AlertPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.AlertPresenter._updateModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.AlertPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.AlertPresenter._AlertPresenter__onFightButtonUpdateEventHandler (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.AlertPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.AlertPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.AlertPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.AlertPresenter._onPrimeTimeStatusUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarSettingsModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.HangarSettingsModel - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.HangarSettingsModel.allVehicles (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.HangarSettingsModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HangarSettingsModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarSettingsModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HangarSettingsModel.getAllVehiclesType (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.Milestones - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.Milestones - **INHERITS** -> gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.Milestones - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.Milestones._member_type_ (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onSaveFilter (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertSection (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselSettingsChange (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselTypeChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateCarousel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onResetFilter (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._generateMappings (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertToModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._getBaseSpecialSection (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- frontline.gui.impl.lobby.hangar_view - **IMPORTS** -> typing (Runtime module namespace reference)
- frontline.gui.impl.lobby.hangar_view.RouterModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.RouterModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.RouterModel.getParams (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.RouterModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.RouterModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.RouterModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.RouterModel.setRoute (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.RouterModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.RouterModel.getRoute (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.RouterModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.RouterModel.setParams (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.RandomHangarBlur - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.RandomHangarBlur - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.RandomHangarBlur.enable (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.RandomHangarBlur - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.RandomHangarBlur._RandomHangarBlur__handleSpaceChange (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.RandomHangarBlur - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.RandomHangarBlur.init (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.RandomHangarBlur - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.RandomHangarBlur.disable (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.RandomHangarBlur - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.RandomHangarBlur.destroy (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onVehicleChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._createTankmanModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__addSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__updateCrewModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._getCallbacks (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__addPerkModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__setCommanderBonus (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onToggleAcceleratedTraining (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__getPerkState (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__buildConfirmationMessage (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onWotPlusStatusChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onOpenCrew (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__calcVehicleBonusDetails (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__getVehicleCrewBoosters (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onCacheResync (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter.createToolTip (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._getCrewPanelState (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__updateAcceleratedTraining (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__setBrotherhoodBonus (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter.finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onToggleIntensiveTraining (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__getIdleCrewState (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onAccelerateCrewTrainingConfirmed (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__addBonusSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__isTankmanTrainedForVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__createVehicleBonusDetail (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__findLessMasteredTman (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__calcOptDeviceBonuses (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onOpenBarracks (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onDogMoreInfoClick (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__addMajorSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__updateModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__setEquipmentsBonuses (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__idleCrewXPUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._onConfigModelUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__updateIntensiveTraining (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__calcVehicleBooster (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.NONE (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.SHELL (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.SECRET (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.BADGE (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.ALL (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.BattleCarouselFilter - **INHERITS** -> gui.filters.carousel_filter.CarouselFilter (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.BattleCarouselFilter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.BattleCarouselFilter._setCriteriaGroups (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter._onMoveSpace (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter._highlight3DEntityAndShowTT (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter.onHighlight3DEntity (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter._fade3DEntityAndHideTT (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter.onFade3DEntity (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter._onCursorOver3DScene (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic - **INHERITS** -> hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic._HangarSelectableLogic__onMouseEnter (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic._onMouseEnter (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic.fini (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic._onMouseDown (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic._HangarSelectableLogic__highlight3DEntity (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic._onNotifyCursorOver3dScene (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic.init (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic._HangarSelectableLogic__fade3DEntity (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic._filterEntity (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic._onMouseUp (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic._onMouseExit (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SettingsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.SettingsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.SettingsPresenter._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SettingsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__onUpdateSetting (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SettingsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.SettingsPresenter._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SettingsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__Any (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SettingsPresenter - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.SettingsPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.SettingsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__fillModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SettingsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.SettingsPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SettingsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__onAccountSettingsUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter - **INHERITS** -> gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter._getListeners (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__onClose (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__updateModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__handleContextMenuClicked (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__onSelectVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.AccountStyles - **INHERITS** -> gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.AccountStyles - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.AccountStyles._AccountStyles__updateCriteria (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.AccountStyles - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.AccountStyles._AccountStyles__onCacheResync (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.AccountStyles - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.AccountStyles.vehiclesWith3DStyles (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.AccountStyles - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.AccountStyles.criteria (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.AccountStyles - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.AccountStyles.initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.AccountStyles - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.AccountStyles.destroy (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.AccountStyles - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.AccountStyles.recalculate (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangarAliases - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent - **INHERITS** -> gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent._setCriteria (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent._VehiclesFilterComponent__onCacheResync (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent._VehiclesFilterComponent__createVehiclesDict (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent.vehicles (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent.criteria (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent.initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent.destroy (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter - **INHERITS** -> gui.shared.view_helpers.emblems.ClanEmblemsHelper (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._getCallbacks (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.hangar_view.MainMenuPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__updateModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__requestClanEmblem (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__clansMenuItemExists (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__onServerSettingsChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.MainMenuPresenter.onPrbEntitySwitched (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.MainMenuPresenter.onClanEmblem32x32Received (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._navigateTo (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__removeClanIconFromMemory (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)