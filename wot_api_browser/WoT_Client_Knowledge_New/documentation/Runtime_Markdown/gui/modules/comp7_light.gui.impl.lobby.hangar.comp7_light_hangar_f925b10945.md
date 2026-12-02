# comp7_light.gui.impl.lobby.hangar.comp7_light_hangar

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.hangar.comp7_light_hangar
- **Objects:** 350
- **Updated:** 2026-12-02 10:58:43

## Objects

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/hangar/comp7_light_hangar.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 68, 
  "attribute_names": [
    "AccountStyles", 
    "AlertMessagePresenter", 
    "COMP7_LIGHT_HANGAR_ALIASES", 
    "ClientSelectableCameraObject", 
    "Comp7CoreVehicleFiltersDataProvider", 
    "Comp7LightCarouselFilter", 
    "Comp7LightHangar", 
    "Comp7LightHangarWindow", 
    "Comp7LightLoadoutPresenter", 
    "Comp7LightOptionalDevicesAssistantPresenter", 
    "Comp7LightRoleSkillSlotPresenter", 
    "Comp7LightUserMissionsPresenter", 
    "Comp7LightVehiclesInfoPresenter", 
    "CrewPresenter", 
    "EVENT_BUS_SCOPE", 
    "EasyTankEquipPresenter", 
    "HANGAR_KEY_BINDINGS", 
    "HANGAR_LOADING_STATE", 
    "HANGAR_VIEW_SETTINGS", 
    "HangarSelectableLogic", 
    "HangarSettingsModel", 
    "HangarVehicleParamsPresenter", 
    "HeroTankPresenter", 
    "IRoutableView", 
    "IStatisticsCollector", 
    "KeyBindingsModel", 
    "MainMenuPresenter", 
    "Milestones", 
    "R", 
    "RANDOM_HANGAR_SOUND_SPACE", 
    "REQ_CRITERIA", 
    "RandomHangarBlur", 
    "RouterModel", 
    "SeasonModifierPresenter", 
    "SettingsPresenter", 
    "SpaceInteractionPresenter", 
    "SubstateRouter", 
    "TeaserPresenter", 
    "VehicleInventoryPresenter", 
    "VehicleMenuPresenter", 
    "VehiclesFilterComponent", 
    "VehiclesStatisticsPresenter", 
    "ViewComponent", 
    "ViewKey", 
    "WindowFlags", 
    "WindowImpl", 
    "_createComp7LightCriteria", 
    "_logger", 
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
    "logging", 
    "nextTick", 
    "showLobbyMenu", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_AccountStyles__onCacheResync", 
    "_AccountStyles__updateCriteria", 
    "_customizationService", 
    "_itemsCache", 
    "criteria", 
    "destroy", 
    "initialize", 
    "recalculate", 
    "vehiclesWith3DStyles"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles._AccountStyles__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles._AccountStyles__updateCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles.recalculate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles.vehiclesWith3DStyles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.COMP7_LIGHT_HANGAR_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "COMP7_LIGHT_BATTLE_RESULTS", 
    "COMP7_LIGHT_LOBBY_HANGAR", 
    "COMP7_LIGHT_PRIME_TIME_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject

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

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject.deselectAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject.onDeselect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject.switchCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7CoreVehicleFiltersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getBaseSpecialSection"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7CoreVehicleFiltersDataProvider._getBaseSpecialSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7CoreVehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightCarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter"
  ]
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightLoadoutPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_STATES_OBSERVER", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getChildComponents"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter.LoadoutPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightLoadoutPresenter._STATES_OBSERVER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightLoadoutPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightLoadoutPresenter._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightLoadoutPresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightOptionalDevicesAssistantPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_STATES_OBSERVER", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightOptionalDevicesAssistantPresenter._STATES_OBSERVER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightOptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightUserMissionsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CHILDREN", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getChildComponents"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightUserMissionsPresenter._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightUserMissionsPresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter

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

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__addBonusSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tman, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__addMajorSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tman, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__addPerkModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skill, state, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__addSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tman, skills, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__buildConfirmationMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__calcOptDeviceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__calcVehicleBonusDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__calcVehicleBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__createVehicleBonusDetail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, bonusType, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__findLessMasteredTman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__getIdleCrewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__getPerkState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (skill, tman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__getVehicleCrewBoosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__idleCrewXPUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__isTankmanTrainedForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__onAccelerateCrewTrainingConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__onDogMoreInfoClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__onOpenBarracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__onOpenCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__onToggleAcceleratedTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__onToggleIntensiveTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__onWotPlusStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__setBrotherhoodBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__setCommanderBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__setEquipmentsBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, man, tankman, battleBoosterBonus, vehicleBonusDetails, vehicleCrewBoosterBonusDetails, optDeviceBonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__updateAcceleratedTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__updateCrewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__updateIntensiveTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._createTankmanModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tman, battleBoosterBonus, isQuickTrainingEnabled, vehicleBonusDetails, vehicleCrewBoosterBonusDetails, optDeviceBonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._getCrewPanelState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "_EasyTankEquipPresenter__appLoader", 
    "_EasyTankEquipPresenter__apply", 
    "_EasyTankEquipPresenter__applyCrew", 
    "_EasyTankEquipPresenter__applyEasyTankEquipPresets", 
    "_EasyTankEquipPresenter__clear", 
    "_EasyTankEquipPresenter__clearProposal", 
    "_EasyTankEquipPresenter__closeConfirmator", 
    "_EasyTankEquipPresenter__createSpecialTooltip", 
    "_EasyTankEquipPresenter__easyTankEquipCtrl", 
    "_EasyTankEquipPresenter__finalizeBottomContent", 
    "_EasyTankEquipPresenter__finalizeCards", 
    "_EasyTankEquipPresenter__finalizeProviders", 
    "_EasyTankEquipPresenter__getCardsLogInfo", 
    "_EasyTankEquipPresenter__getCrewPresetDataForApplying", 
    "_EasyTankEquipPresenter__getPresetsDataForApplying", 
    "_EasyTankEquipPresenter__initializeBottomContent", 
    "_EasyTankEquipPresenter__initializeCards", 
    "_EasyTankEquipPresenter__initializeProviders", 
    "_EasyTankEquipPresenter__itemsCache", 
    "_EasyTankEquipPresenter__onClose", 
    "_EasyTankEquipPresenter__onDealPanelCancelled", 
    "_EasyTankEquipPresenter__onDealPanelConfirmed", 
    "_EasyTankEquipPresenter__onExit", 
    "_EasyTankEquipPresenter__onInventoryUpdate", 
    "_EasyTankEquipPresenter__onItemsCacheSyncCompleted", 
    "_EasyTankEquipPresenter__onMoneyUpdated", 
    "_EasyTankEquipPresenter__onSelectProposal", 
    "_EasyTankEquipPresenter__onSettingsChange", 
    "_EasyTankEquipPresenter__onSwapSlots", 
    "_EasyTankEquipPresenter__onSwitchPreset", 
    "_EasyTankEquipPresenter__saveAccountSettings", 
    "_EasyTankEquipPresenter__update", 
    "_EasyTankEquipPresenter__updateCardsBalances", 
    "_EasyTankEquipPresenter__updateDealPanelPrices", 
    "_EasyTankEquipPresenter__updateTTC", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "copyVehicle", 
    "createToolTip", 
    "onEntered", 
    "onExit", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__applyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__applyEasyTankEquipPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__clearProposal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__closeConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__createSpecialTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipId, specialArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeBottomContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__getCardsLogInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__getCrewPresetDataForApplying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__getPresetsDataForApplying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeBottomContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onDealPanelCancelled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onDealPanelConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onInventoryUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onItemsCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onMoneyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onSelectProposal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onSwapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onSwitchPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__saveAccountSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__updateCardsBalances

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__updateDealPanelPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__updateTTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter.copyVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter.onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter.onExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HANGAR_KEY_BINDINGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hangarKeyBindings

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HANGAR_LOADING_STATE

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

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HANGAR_VIEW_SETTINGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hangarView

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_HangarSelectableLogic__fade3DEntity", 
    "_HangarSelectableLogic__hangarSpace", 
    "_HangarSelectableLogic__highlight3DEntity", 
    "_HangarSelectableLogic__onMouseEnter", 
    "_filterEntity", 
    "_onMouseDown", 
    "_onMouseEnter", 
    "_onMouseExit", 
    "_onMouseUp", 
    "_onNotifyCursorOver3dScene", 
    "fini", 
    "init"
  ], 
  "bases": [
    "hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic._HangarSelectableLogic__fade3DEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic._HangarSelectableLogic__highlight3DEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic._HangarSelectableLogic__onMouseEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Controls and Input

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic._filterEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic._onMouseDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Controls and Input

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic._onMouseEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Controls and Input

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic._onMouseExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Controls and Input

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic._onMouseUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Controls and Input

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic._onNotifyCursorOver3dScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isCursorOver3dScene)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSettingsModel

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

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSettingsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSettingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSettingsModel.allVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSettingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSettingsModel.getAllVehiclesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSettingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter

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

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onInteractorUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onItemUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter._getAdvancedParamTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter._getComparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter._getDefaultVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Events and Handlers, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter._getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter._isAdditionalValueEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter._isExtraParamEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter.updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter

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

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter._HeroTankPresenter__clearMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Battle Interface and HUD, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter._HeroTankPresenter__fillHeroTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter._HeroTankPresenter__getCorrectedMarkerPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Battle Interface and HUD, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter._HeroTankPresenter__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IRoutableView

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

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IRoutableView.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IRoutableView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector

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

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector.getSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector.needCollectSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector.needCollectSystemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector.noteHangarLoadingState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector.noteLastArenaData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector.update

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.KeyBindingsModel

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

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.KeyBindingsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.KeyBindingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.KeyBindingsModel.getVehicleMenuType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.KeyBindingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.KeyBindingsModel.vehicleMenu

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.KeyBindingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Milestones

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

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Milestones._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Milestones"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.R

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

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RANDOM_HANGAR_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA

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

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RandomHangarBlur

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

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RandomHangarBlur._RandomHangarBlur__handleSpaceChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RandomHangarBlur"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RandomHangarBlur.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RandomHangarBlur"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RandomHangarBlur.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RandomHangarBlur"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RandomHangarBlur.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RandomHangarBlur"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RandomHangarBlur.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RandomHangarBlur"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RouterModel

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

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RouterModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RouterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RouterModel.getParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RouterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RouterModel.getRoute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RouterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RouterModel.setParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RouterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RouterModel.setRoute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RouterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fade3DEntityAndHideTT", 
    "_finalize", 
    "_getEvents", 
    "_highlight3DEntityAndShowTT", 
    "_onCursorOver3DScene", 
    "_onLoading", 
    "_onMoveSpace", 
    "onFade3DEntity", 
    "onHighlight3DEntity", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter._fade3DEntityAndHideTT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter._highlight3DEntityAndShowTT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter._onCursorOver3DScene

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter._onMoveSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter.onFade3DEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter.onHighlight3DEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SubstateRouter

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

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SubstateRouter.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SubstateRouter.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SubstateRouter.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SubstateRouter.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter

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

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter._TeaserPresenter__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter._TeaserPresenter__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter._TeaserPresenter__onClose

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter._TeaserPresenter__onImageLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestedTeaserID, image)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter._TeaserPresenter__onTeaserReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teaserData, showCallback, closeCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter._TeaserPresenter__prepareData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teaserData, promoCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_VehicleInventoryPresenter__battlePass", 
    "_VehicleInventoryPresenter__getCurrentArenaBonusType", 
    "_VehicleInventoryPresenter__getTelecomRentStatus", 
    "_VehicleInventoryPresenter__invalidateSelectedVehicle", 
    "_VehicleInventoryPresenter__isTelecomRentalsEnabled", 
    "_VehicleInventoryPresenter__lobbyContext", 
    "_VehicleInventoryPresenter__onBattlePassSettingsChanged", 
    "_VehicleInventoryPresenter__onBuySlot", 
    "_VehicleInventoryPresenter__onCacheResync", 
    "_VehicleInventoryPresenter__onGoBuyVehicle", 
    "_VehicleInventoryPresenter__onGoRecoverVehicle", 
    "_VehicleInventoryPresenter__onSelectVehicle", 
    "_VehicleInventoryPresenter__onTelecomPendingRentChanged", 
    "_VehicleInventoryPresenter__onTokensUpdated", 
    "_VehicleInventoryPresenter__onVehicleChanged", 
    "_VehicleInventoryPresenter__updateModel", 
    "_VehicleInventoryPresenter__updateSelectedModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_autoSelectVehicle", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_getIsBpEntityValid", 
    "_itemsCache", 
    "_onLoading", 
    "createToolTipContent", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__getCurrentArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__getTelecomRentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__invalidateSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Security and Validation, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__isTelecomRentalsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onBattlePassSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onBuySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onGoBuyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onGoRecoverVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onSelectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onTelecomPendingRentChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onTokensUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__updateSelectedModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._autoSelectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._getIsBpEntityValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter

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

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter._VehicleMenuPresenter__initMenuEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter._VehicleMenuPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter.cameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_VehiclesStatisticsPresenter__battlePass", 
    "_VehiclesStatisticsPresenter__convertToStatisticsModel", 
    "_VehiclesStatisticsPresenter__fillVehicles", 
    "_VehiclesStatisticsPresenter__getVehicleStatus", 
    "_VehiclesStatisticsPresenter__isVehicleProBoosted", 
    "_VehiclesStatisticsPresenter__itemsCache", 
    "_VehiclesStatisticsPresenter__onBPVehiclesPointsUpdated", 
    "_VehiclesStatisticsPresenter__onPlatoonMembersUpdate", 
    "_VehiclesStatisticsPresenter__onPrbSwitch", 
    "_VehiclesStatisticsPresenter__onRestBonusUpdated", 
    "_VehiclesStatisticsPresenter__onUpdateVehicles", 
    "_VehiclesStatisticsPresenter__onVehicleClientStateChanged", 
    "_VehiclesStatisticsPresenter__onWotPlusDataChanged", 
    "_VehiclesStatisticsPresenter__platoonCtrl", 
    "_VehiclesStatisticsPresenter__rentalsCtrl", 
    "_VehiclesStatisticsPresenter__restBonusCtrl", 
    "_VehiclesStatisticsPresenter__updateVehicles", 
    "_VehiclesStatisticsPresenter__wotPlusCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getDailyXPFactor", 
    "_getEvents", 
    "_getMaxBpScore", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__convertToStatisticsModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, accountRandomStats, prestigeLevel, isProBoosted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__fillVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__getVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__isVehicleProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onBPVehiclesPointsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPlatoonMembersUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPrbSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onRestBonusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onUpdateVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onVehicleClientStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onWotPlusDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__updateVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._getDailyXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._getMaxBpScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent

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

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent"
}

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent"
}

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent"
}

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent"
}

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent"
}

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent"
}

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent"
}

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent"
}

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent"
}

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent"
}

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent"
}

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent"
}

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent"
}

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent"
}

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent"
}

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent"
}

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent"
}

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent"
}

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent"
}

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent"
}

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent"
}

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewKey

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

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowFlags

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Python API and Object Model

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Python API and Object Model

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar._createComp7LightCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.app_getter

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

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.g_currentPreviewVehicle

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

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.g_currentVehicle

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

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.getMenuItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Timers and Scheduling

### comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.showLobbyMenu

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

## Relationships

- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightUserMissionsPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightUserMissionsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightUserMissionsPresenter._getChildComponents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.COMP7_LIGHT_HANGAR_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector.reset (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector.getStatistics (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector.stop (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector.update (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector.getSessionData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector.fini (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector.start (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector.init (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7CoreVehicleFiltersDataProvider - **INHERITS** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7CoreVehicleFiltersDataProvider - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7CoreVehicleFiltersDataProvider._getBaseSpecialSection (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.app_getter - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__isTelecomRentalsEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._getIsBpEntityValid (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._getCallbacks (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onCacheResync (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onBattlePassSettingsChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onTokensUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onVehicleChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__getTelecomRentStatus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onGoBuyVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onSelectVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._autoSelectVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__updateSelectedModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__getCurrentArenaBonusType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onGoRecoverVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onTelecomPendingRentChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onBuySlot (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__updateModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter.onPrbEntitySwitched (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__invalidateSelectedVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IRoutableView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IRoutableView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.IRoutableView.getRouterModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl._onClosed (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl._onMinimize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl.center (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl.area (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl.move (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl.cascade (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl.windowModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowImpl._onDecoratorReady (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightOptionalDevicesAssistantPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightOptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightOptionalDevicesAssistantPresenter._STATES_OBSERVER (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent.setEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._initChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._prepareChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent.dependencies (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent.getChildByPosId (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._setChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._registerChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._constructChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent.prepare (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._prepareChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._removeChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._getChildComponents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._unregisterChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._getRoot (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent.dependents (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._getChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightLoadoutPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.loadout_presenter.LoadoutPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightLoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightLoadoutPresenter._STATES_OBSERVER (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightLoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightLoadoutPresenter._getChildComponents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter - **INHERITS** -> gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter._isAdditionalValueEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter._getVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter._getComparator (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onItemUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onInteractorUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter.updateModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter._getDefaultVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter._isExtraParamEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarVehicleParamsPresenter._getAdvancedParamTooltip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter._getListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter._HeroTankPresenter__onCacheResync (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter._HeroTankPresenter__clearMarkers (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter._HeroTankPresenter__getCorrectedMarkerPosition (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HeroTankPresenter._HeroTankPresenter__fillHeroTank (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.KeyBindingsModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.KeyBindingsModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.KeyBindingsModel.getVehicleMenuType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.KeyBindingsModel - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.KeyBindingsModel.vehicleMenu (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.KeyBindingsModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.KeyBindingsModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__applyEasyTankEquipPresets (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._getCallbacks (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__getCardsLogInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__getPresetsDataForApplying (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__clearProposal (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__updateDealPanelPrices (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter.copyVehicle (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onSwapSlots (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onSettingsChange (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onSelectProposal (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onSwitchPreset (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__apply (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter.createToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onClose (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onDealPanelConfirmed (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onMoneyUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeBottomContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeBottomContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeCards (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onItemsCacheSyncCompleted (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__closeConfirmator (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeProviders (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onDealPanelCancelled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__update (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__applyCrew (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter.onExit (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter.onEntered (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__createSpecialTooltip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__updateTTC (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__getCrewPresetDataForApplying (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__saveAccountSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__updateCardsBalances (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeProviders (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__clear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeCards (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onInventoryUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onExit (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter._TeaserPresenter__onTeaserReceived (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter.prepare (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter._TeaserPresenter__onImageLoaded (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter._TeaserPresenter__clear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter._TeaserPresenter__onClose (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter._TeaserPresenter__prepareData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.TeaserPresenter._TeaserPresenter__onClick (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HANGAR_LOADING_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter.cameraController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onNavigate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter._VehicleMenuPresenter__updateModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanging (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehicleMenuPresenter._VehicleMenuPresenter__initMenuEntries (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPlatoonMembersUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._getDailyXPFactor (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__isVehicleProBoosted (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onVehicleClientStateChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__getVehicleStatus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__fillVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__updateVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onBPVehiclesPointsUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__convertToStatisticsModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onRestBonusUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._getMaxBpScore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPrbSwitch (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onWotPlusDataChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onUpdateVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SubstateRouter - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SubstateRouter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SubstateRouter.fini (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SubstateRouter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SubstateRouter.onEnterState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SubstateRouter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SubstateRouter.isObservingState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SubstateRouter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SubstateRouter.init (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightCarouselFilter - **INHERITS** -> gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSettingsModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSettingsModel - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSettingsModel.allVehicles (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSettingsModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSettingsModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSettingsModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSettingsModel.getAllVehiclesType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Milestones - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Milestones - **INHERITS** -> gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Milestones - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Milestones._member_type_ (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RouterModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RouterModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RouterModel.getParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RouterModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RouterModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RouterModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RouterModel.setRoute (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RouterModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RouterModel.getRoute (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RouterModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RouterModel.setParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RandomHangarBlur - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RandomHangarBlur - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RandomHangarBlur.enable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RandomHangarBlur - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RandomHangarBlur._RandomHangarBlur__handleSpaceChange (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RandomHangarBlur - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RandomHangarBlur.init (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RandomHangarBlur - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RandomHangarBlur.disable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RandomHangarBlur - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.RandomHangarBlur.destroy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__onVehicleChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._createTankmanModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__addSkills (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__updateCrewModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._getCallbacks (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__addPerkModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__setCommanderBonus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__onToggleAcceleratedTraining (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__getPerkState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__buildConfirmationMessage (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__onWotPlusStatusChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__onOpenCrew (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__calcVehicleBonusDetails (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__getVehicleCrewBoosters (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__onCacheResync (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter.createToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._getCrewPanelState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__updateAcceleratedTraining (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__setBrotherhoodBonus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter.finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__onToggleIntensiveTraining (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__getIdleCrewState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__onAccelerateCrewTrainingConfirmed (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__addBonusSkills (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__isTankmanTrainedForVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__createVehicleBonusDetail (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__findLessMasteredTman (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__calcOptDeviceBonuses (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__onOpenBarracks (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__onDogMoreInfoClick (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__addMajorSkills (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__updateModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__setEquipmentsBonuses (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__idleCrewXPUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._onConfigModelUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__updateIntensiveTraining (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.CrewPresenter._CrewPresenter__calcVehicleBooster (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.NONE (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.SHELL (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.SECRET (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.BADGE (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.ALL (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles - **INHERITS** -> gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles._AccountStyles__updateCriteria (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles._AccountStyles__onCacheResync (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles.vehiclesWith3DStyles (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles.criteria (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles.initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles.destroy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AccountStyles.recalculate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter._onMoveSpace (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter._highlight3DEntityAndShowTT (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter.onHighlight3DEntity (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter._fade3DEntityAndHideTT (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter.onFade3DEntity (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SpaceInteractionPresenter._onCursorOver3DScene (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic - **INHERITS** -> hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic._HangarSelectableLogic__onMouseEnter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic._onMouseEnter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic.fini (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic._onMouseDown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic._HangarSelectableLogic__highlight3DEntity (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic._onNotifyCursorOver3dScene (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic.init (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic._HangarSelectableLogic__fade3DEntity (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic._filterEntity (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic._onMouseUp (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.HangarSelectableLogic._onMouseExit (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject - **INHERITS** -> ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject.state (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.ClientSelectableCameraObject.setState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SettingsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SettingsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SettingsPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SettingsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SettingsPresenter._SettingsPresenter__onUpdateSetting (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SettingsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SettingsPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SettingsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SettingsPresenter._SettingsPresenter__Any (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SettingsPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SettingsPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SettingsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SettingsPresenter._SettingsPresenter__fillModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SettingsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SettingsPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SettingsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SettingsPresenter._SettingsPresenter__onAccountSettingsUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SeasonModifierPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SeasonModifierPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SeasonModifierPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SeasonModifierPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SeasonModifierPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SeasonModifierPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SeasonModifierPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SeasonModifierPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SeasonModifierPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SeasonModifierPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.SeasonModifierPresenter._SeasonModifierPresenter__updateData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightRoleSkillSlotPresenter - **INHERITS** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightRoleSkillSlotPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightRoleSkillSlotPresenter._modeController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightRoleSkillSlotPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightRoleSkillSlotPresenter._roleSkillTooltipId (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightVehiclesInfoPresenter - **INHERITS** -> comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightVehiclesInfoPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightVehiclesInfoPresenter._modeController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangarWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangarWindow - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangarWindow._onReady (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AlertMessagePresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AlertMessagePresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AlertMessagePresenter._AlertMessagePresenter__onClick (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AlertMessagePresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AlertMessagePresenter._getCallbacks (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AlertMessagePresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AlertMessagePresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AlertMessagePresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AlertMessagePresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AlertMessagePresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AlertMessagePresenter._AlertMessagePresenter__getAlertState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AlertMessagePresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AlertMessagePresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AlertMessagePresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.AlertMessagePresenter._AlertMessagePresenter__updateAlertData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangar - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangar - **INHERITS** -> gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangar - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangar.getRouterModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangar - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangar._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangar - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangar._unsubscribe (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangar - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangar._Comp7LightHangar__app (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangar - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangar._getChildComponents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangar - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangar.blur (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangar - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangar._subscribe (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangar - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangar._onShown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangar - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangar._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangar - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangar._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangar - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangar._Comp7LightHangar__createSelectableLogic (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangar - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.Comp7LightHangar._Comp7LightHangar__escapeHandler (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesFilterComponent - **INHERITS** -> gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesFilterComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesFilterComponent._setCriteria (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesFilterComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesFilterComponent._VehiclesFilterComponent__onCacheResync (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesFilterComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesFilterComponent._VehiclesFilterComponent__createVehiclesDict (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesFilterComponent - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesFilterComponent.vehicles (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesFilterComponent - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesFilterComponent.criteria (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesFilterComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesFilterComponent.initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesFilterComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.VehiclesFilterComponent.destroy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter - **INHERITS** -> gui.shared.view_helpers.emblems.ClanEmblemsHelper (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter._getCallbacks (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter._MainMenuPresenter__updateModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter._MainMenuPresenter__requestClanEmblem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter._MainMenuPresenter__clansMenuItemExists (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter._MainMenuPresenter__onServerSettingsChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter.onPrbEntitySwitched (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter.onClanEmblem32x32Received (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter._navigateTo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.MainMenuPresenter._MainMenuPresenter__removeClanIconFromMemory (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.comp7_light_hangar.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)