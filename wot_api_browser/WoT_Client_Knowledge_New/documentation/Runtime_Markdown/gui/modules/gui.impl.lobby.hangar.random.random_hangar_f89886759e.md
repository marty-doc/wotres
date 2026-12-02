# gui.impl.lobby.hangar.random.random_hangar

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.hangar.random.random_hangar
- **Objects:** 350
- **Updated:** 2026-12-02 11:12:22

## Objects

### gui.impl.lobby.hangar.random.random_hangar

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/random/random_hangar.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 70, 
  "attribute_names": [
    "AccountStyles", 
    "BattlePassCarouselFilter", 
    "ClientSelectableCameraObject", 
    "CrewPresenter", 
    "DynamicEconomicsPresenter", 
    "EVENT_BUS_SCOPE", 
    "EasyTankEquipPresenter", 
    "HANGAR_KEY_BINDINGS", 
    "HANGAR_LOADING_STATE", 
    "HANGAR_VIEW_SETTINGS", 
    "HangarSelectableLogic", 
    "HangarSettingsModel", 
    "HangarVehicleParamsPresenter", 
    "HangarWindow", 
    "HeroTankPresenter", 
    "IOffersBannerController", 
    "IRoutableView", 
    "IStatisticsCollector", 
    "KeyBindingsModel", 
    "LoadoutPresenter", 
    "LootboxEntryPointPresenter", 
    "MainMenuPresenter", 
    "MainPluginsPresenter", 
    "ManageableVehiclePlaylistsPresenter", 
    "Milestones", 
    "OptionalDevicesAssistantPresenter", 
    "PetObjectTooltipPresenter", 
    "R", 
    "RANDOM_HANGAR_SOUND_SPACE", 
    "RANDOM_MODE_CRITERIA", 
    "REQ_CRITERIA", 
    "RandomHangar", 
    "RandomHangarBlur", 
    "RouterModel", 
    "SettingsPresenter", 
    "SpaceInteractionPresenter", 
    "SubstateRouter", 
    "TeaserPresenter", 
    "UserMissionsPresenter", 
    "VehicleFiltersDataProvider", 
    "VehicleInventoryPresenter", 
    "VehicleMenuPresenter", 
    "VehiclePlaylistsPresenter", 
    "VehiclesFilterComponent", 
    "VehiclesInfoPresenter", 
    "VehiclesStatisticsPresenter", 
    "ViewComponent", 
    "WindowFlags", 
    "WindowImpl", 
    "absolute_import", 
    "app_getter", 
    "collectDynamicRandomHangarPresenters", 
    "dependency", 
    "events", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_eventBus", 
    "g_playerEvents", 
    "getLobbyStateMachine", 
    "getMenuItems", 
    "nextTick", 
    "partial", 
    "showLobbyMenu", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.BattlePassCarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattlePassCarouselFilter__battlePassController", 
    "load", 
    "save"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CarouselFilter"
  ]
}

**Additional Topics:** Hangar and Garage, Battle Logic, Equipment and Consumables

### gui.impl.lobby.hangar.random.random_hangar.BattlePassCarouselFilter.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.BattlePassCarouselFilter"
}

**Additional Topics:** Hangar and Garage, Battle Logic, Equipment and Consumables

### gui.impl.lobby.hangar.random.random_hangar.BattlePassCarouselFilter.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.BattlePassCarouselFilter"
}

**Additional Topics:** Hangar and Garage, Battle Logic, Equipment and Consumables

### gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject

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

### gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject.deselectAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject.onDeselect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject.onSelect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject.switchCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.CrewPresenter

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

### gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_DynamicEconomicsPresenter__hangarGuiCtrl", 
    "_DynamicEconomicsPresenter__lobbyContext", 
    "_DynamicEconomicsPresenter__onServerSettingsChanged", 
    "_DynamicEconomicsPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter._DynamicEconomicsPresenter__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter._DynamicEconomicsPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter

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

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__applyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__applyEasyTankEquipPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__clearProposal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__closeConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__createSpecialTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipId, specialArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeBottomContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__getCardsLogInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__getCrewPresetDataForApplying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__getPresetsDataForApplying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeBottomContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onDealPanelCancelled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onDealPanelConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onInventoryUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onItemsCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onMoneyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onSelectProposal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onSwapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onSwitchPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__saveAccountSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__updateCardsBalances

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__updateDealPanelPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__updateTTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter.copyVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter.onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter.onExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.HANGAR_KEY_BINDINGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hangarKeyBindings

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.HANGAR_LOADING_STATE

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

### gui.impl.lobby.hangar.random.random_hangar.HangarSettingsModel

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

### gui.impl.lobby.hangar.random.random_hangar.HangarSettingsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.HangarSettingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.random.random_hangar.HangarSettingsModel.allVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.HangarSettingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.random.random_hangar.HangarSettingsModel.getAllVehiclesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.HangarSettingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter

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

### gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onInteractorUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onItemUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter._getAdvancedParamTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter._getComparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter._getDefaultVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter._getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter._isAdditionalValueEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter._isExtraParamEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter.updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.HangarWindow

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.HangarWindow._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.HangarWindow"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter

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

### gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter._HeroTankPresenter__clearMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Battle Interface and HUD, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter._HeroTankPresenter__fillHeroTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter._HeroTankPresenter__getCorrectedMarkerPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Battle Interface and HUD, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter._HeroTankPresenter__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.IRoutableView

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

### gui.impl.lobby.hangar.random.random_hangar.IRoutableView.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.IRoutableView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector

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

### gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector.getSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector.needCollectSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector.needCollectSystemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector.noteHangarLoadingState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector.noteLastArenaData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector.update

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.KeyBindingsModel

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

### gui.impl.lobby.hangar.random.random_hangar.KeyBindingsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.KeyBindingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.KeyBindingsModel.getVehicleMenuType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.KeyBindingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.KeyBindingsModel.vehicleMenu

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.KeyBindingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "_LoadoutPresenter__canChangeVehicle", 
    "_LoadoutPresenter__createVehicleCopy", 
    "_LoadoutPresenter__createVehicleItem", 
    "_LoadoutPresenter__doChangeSetupIndex", 
    "_LoadoutPresenter__getVehicle", 
    "_LoadoutPresenter__isAmmunitionPanelDisabled", 
    "_LoadoutPresenter__isNewSetupLayoutIndexValid", 
    "_LoadoutPresenter__itemsCache", 
    "_LoadoutPresenter__loadoutController", 
    "_LoadoutPresenter__onAcceptComplete", 
    "_LoadoutPresenter__onCacheResync", 
    "_LoadoutPresenter__onChangeSetupIndex", 
    "_LoadoutPresenter__onDoLeaveAction", 
    "_LoadoutPresenter__onItemUpdated", 
    "_LoadoutPresenter__onKickedFromPrebattle", 
    "_LoadoutPresenter__onMembersUpdate", 
    "_LoadoutPresenter__onPanelSlotSelect", 
    "_LoadoutPresenter__onPrebattleLeft", 
    "_LoadoutPresenter__onRevert", 
    "_LoadoutPresenter__onSpecializationSelect", 
    "_LoadoutPresenter__onVehicleChanged", 
    "_LoadoutPresenter__platoonCtrl", 
    "_LoadoutPresenter__setCurrentSection", 
    "_LoadoutPresenter__updateModel", 
    "_STATES_OBSERVER", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createAmmunitionGroupsController", 
    "_finalize", 
    "_getBackportTooltipData", 
    "_getChildComponents", 
    "_getEquipmentsPairs", 
    "_getEvents", 
    "_getGroupController", 
    "_getListeners", 
    "_onLoading", 
    "_recreateVehicleSetups", 
    "_updateAmmunitionGroupsController", 
    "createToolTip", 
    "getSlotSelectionObserver", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__createVehicleCopy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__createVehicleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__doChangeSetupIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__isAmmunitionPanelDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__isNewSetupLayoutIndexValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hudGroupID, newLayoutIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__onAcceptComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__onChangeSetupIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__onDoLeaveAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__onItemUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__onKickedFromPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__onMembersUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__onPanelSlotSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupId, sectionName, slotIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__onPrebattleLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__onRevert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__onSpecializationSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__setCurrentSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._STATES_OBSERVER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._createAmmunitionGroupsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._getBackportTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._getEquipmentsPairs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._getGroupController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._recreateVehicleSetups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._updateAmmunitionGroupsController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter.getSlotSelectionObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.MainPluginsPresenter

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
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.MainPluginsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.MainPluginsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.Milestones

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

### gui.impl.lobby.hangar.random.random_hangar.Milestones._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.Milestones"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter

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

### gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onEquipEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__validateWotPlusOptDeviseAssistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userHasSubscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter._STATES_OBSERVER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter._createOptionalDevicesAssistantPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter._removeOptionalDevicesAssistantPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter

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

### gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter._PetObjectTooltipPresenter__getTooltipToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hoveredObj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverInEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverOutEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.RandomHangar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_RandomHangar__app", 
    "_RandomHangar__createSelectableLogic", 
    "_RandomHangar__escapeHandler", 
    "_RandomHangar__offersBannerController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getChildComponents", 
    "_initializeRouter", 
    "_onHidden", 
    "_onLoading", 
    "_onShown", 
    "_subscribe", 
    "_unsubscribe", 
    "blur", 
    "getRouterModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.RandomHangar._RandomHangar__app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.RandomHangar"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.RandomHangar._RandomHangar__createSelectableLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.RandomHangar"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.RandomHangar._RandomHangar__escapeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.RandomHangar"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.RandomHangar._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.RandomHangar"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.RandomHangar._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.RandomHangar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.RandomHangar._initializeRouter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.RandomHangar"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.RandomHangar._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.RandomHangar"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.RandomHangar._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.RandomHangar"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.RandomHangar._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.RandomHangar"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.RandomHangar._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.RandomHangar"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.RandomHangar._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.RandomHangar"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.RandomHangar.blur

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.RandomHangar"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.RandomHangar.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.RandomHangar"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.RandomHangarBlur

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

### gui.impl.lobby.hangar.random.random_hangar.RandomHangarBlur._RandomHangarBlur__handleSpaceChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.RandomHangarBlur"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.RandomHangarBlur.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.RandomHangarBlur"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.RandomHangarBlur.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.RandomHangarBlur"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.RandomHangarBlur.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.RandomHangarBlur"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.RandomHangarBlur.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.RandomHangarBlur"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.RouterModel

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

### gui.impl.lobby.hangar.random.random_hangar.RouterModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.RouterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.RouterModel.getParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.RouterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.RouterModel.getRoute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.RouterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.RouterModel.setParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.RouterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.RouterModel.setRoute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.RouterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.SubstateRouter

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

### gui.impl.lobby.hangar.random.random_hangar.SubstateRouter.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.SubstateRouter.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.SubstateRouter.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.SubstateRouter.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter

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

### gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter._TeaserPresenter__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter._TeaserPresenter__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter._TeaserPresenter__onClose

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter._TeaserPresenter__onImageLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestedTeaserID, image)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter._TeaserPresenter__onTeaserReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teaserData, showCallback, closeCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter._TeaserPresenter__prepareData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teaserData, promoCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider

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

### gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionKey, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertToModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselTypeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onResetFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onSaveFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateCarousel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider._generateMappings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider._getBaseSpecialSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter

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

### gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__getCurrentArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__getTelecomRentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__invalidateSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Security and Validation, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__isTelecomRentalsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onBattlePassSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onBuySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onGoBuyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onGoRecoverVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onSelectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onTelecomPendingRentChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onTokensUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__updateSelectedModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._autoSelectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._getIsBpEntityValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter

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

### gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__initMenuEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter.cameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_VehiclesFilterComponent__createVehiclesDict", 
    "_VehiclesFilterComponent__onCacheResync", 
    "_itemsCache", 
    "_setCriteria", 
    "criteria", 
    "destroy", 
    "initialize", 
    "vehicles"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent._VehiclesFilterComponent__createVehiclesDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent._VehiclesFilterComponent__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent._setCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter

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

### gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter._toModelItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter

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

### gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__convertToStatisticsModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, accountRandomStats, prestigeLevel, isProBoosted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__fillVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__getVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__isVehicleProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onBPVehiclesPointsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPlatoonMembersUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPrbSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onRestBonusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onUpdateVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onVehicleClientStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onWotPlusDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__updateVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._getDailyXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._getMaxBpScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.ViewComponent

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

### gui.impl.lobby.hangar.random.random_hangar.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ViewComponent"
}

### gui.impl.lobby.hangar.random.random_hangar.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ViewComponent"
}

### gui.impl.lobby.hangar.random.random_hangar.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ViewComponent"
}

### gui.impl.lobby.hangar.random.random_hangar.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ViewComponent"
}

### gui.impl.lobby.hangar.random.random_hangar.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ViewComponent"
}

### gui.impl.lobby.hangar.random.random_hangar.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ViewComponent"
}

### gui.impl.lobby.hangar.random.random_hangar.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ViewComponent"
}

### gui.impl.lobby.hangar.random.random_hangar.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ViewComponent"
}

### gui.impl.lobby.hangar.random.random_hangar.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ViewComponent"
}

### gui.impl.lobby.hangar.random.random_hangar.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ViewComponent"
}

### gui.impl.lobby.hangar.random.random_hangar.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ViewComponent"
}

### gui.impl.lobby.hangar.random.random_hangar.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ViewComponent"
}

### gui.impl.lobby.hangar.random.random_hangar.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ViewComponent"
}

### gui.impl.lobby.hangar.random.random_hangar.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ViewComponent"
}

### gui.impl.lobby.hangar.random.random_hangar.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ViewComponent"
}

### gui.impl.lobby.hangar.random.random_hangar.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ViewComponent"
}

### gui.impl.lobby.hangar.random.random_hangar.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ViewComponent"
}

### gui.impl.lobby.hangar.random.random_hangar.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ViewComponent"
}

### gui.impl.lobby.hangar.random.random_hangar.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ViewComponent"
}

### gui.impl.lobby.hangar.random.random_hangar.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ViewComponent"
}

### gui.impl.lobby.hangar.random.random_hangar.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.ViewComponent"
}

### gui.impl.lobby.hangar.random.random_hangar.WindowFlags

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

### gui.impl.lobby.hangar.random.random_hangar.WindowImpl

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

### gui.impl.lobby.hangar.random.random_hangar.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Python API and Object Model

### gui.impl.lobby.hangar.random.random_hangar.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Python API and Object Model

### gui.impl.lobby.hangar.random.random_hangar.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.random_hangar.WindowImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.app_getter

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

### gui.impl.lobby.hangar.random.random_hangar.collectDynamicRandomHangarPresenters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.g_currentPreviewVehicle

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

### gui.impl.lobby.hangar.random.random_hangar.g_currentVehicle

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

### gui.impl.lobby.hangar.random.random_hangar.getMenuItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.random.random_hangar.showLobbyMenu

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

## Relationships

- gui.impl.lobby.hangar.random.random_hangar.SubstateRouter - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.SubstateRouter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.SubstateRouter.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.SubstateRouter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.SubstateRouter.onEnterState (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.SubstateRouter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.SubstateRouter.isObservingState (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.SubstateRouter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.SubstateRouter.init (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector.reset (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector.getStatistics (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector.stop (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector.update (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector.getSessionData (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector.start (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector.init (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.app_getter - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__isTelecomRentalsEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._getIsBpEntityValid (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onCacheResync (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onBattlePassSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onTokensUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onVehicleChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__getTelecomRentStatus (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onGoBuyVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onSelectVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._autoSelectVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__updateSelectedModel (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__getCurrentArenaBonusType (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onGoRecoverVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onTelecomPendingRentChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onBuySlot (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__invalidateSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.IRoutableView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.IRoutableView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.IRoutableView.getRouterModel (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HangarWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.HangarWindow - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HangarWindow._onReady (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.BattlePassCarouselFilter - **INHERITS** -> gui.filters.carousel_filter.CarouselFilter (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.BattlePassCarouselFilter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.BattlePassCarouselFilter.load (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.BattlePassCarouselFilter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.BattlePassCarouselFilter.save (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter._STATES_OBSERVER (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onVehicleChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter._createOptionalDevicesAssistantPanel (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onEquipEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter._removeOptionalDevicesAssistantPanel (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__validateWotPlusOptDeviseAssistance (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent - **INHERITS** -> gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent._setCriteria (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent._VehiclesFilterComponent__onCacheResync (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent._VehiclesFilterComponent__createVehiclesDict (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent.vehicles (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent.criteria (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent.initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesFilterComponent.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.MainPluginsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.MainPluginsPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.MainPluginsPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject - **INHERITS** -> ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject.state (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ClientSelectableCameraObject.setState (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter - **INHERITS** -> gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter._isAdditionalValueEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter._getVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter._getComparator (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onItemUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onInteractorUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter.updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter._getDefaultVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter._isExtraParamEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HangarVehicleParamsPresenter._getAdvancedParamTooltip (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesInfoPresenter._toModelItem (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter._HeroTankPresenter__onCacheResync (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter._HeroTankPresenter__clearMarkers (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter._HeroTankPresenter__getCorrectedMarkerPosition (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HeroTankPresenter._HeroTankPresenter__fillHeroTank (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.KeyBindingsModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.KeyBindingsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.KeyBindingsModel.getVehicleMenuType (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.KeyBindingsModel - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.KeyBindingsModel.vehicleMenu (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.KeyBindingsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.KeyBindingsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__applyEasyTankEquipPresets (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__getCardsLogInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__getPresetsDataForApplying (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__clearProposal (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__updateDealPanelPrices (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter.copyVehicle (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onSwapSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onSettingsChange (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onSelectProposal (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onSwitchPreset (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__apply (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onClose (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onDealPanelConfirmed (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onMoneyUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeBottomContent (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeBottomContent (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeCards (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onItemsCacheSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__closeConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeProviders (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onDealPanelCancelled (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__update (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__applyCrew (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter.onExit (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter.onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__createSpecialTooltip (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__updateTTC (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__getCrewPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__saveAccountSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__updateCardsBalances (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeProviders (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__clear (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeCards (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onInventoryUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onExit (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__onSpecializationSelect (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._getEquipmentsPairs (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__setCurrentSection (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__onAcceptComplete (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__onChangeSetupIndex (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__onRevert (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__createVehicleCopy (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._createAmmunitionGroupsController (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__getVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__doChangeSetupIndex (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._recreateVehicleSetups (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._getGroupController (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._updateAmmunitionGroupsController (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._VIEW_MODEL (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__onCacheResync (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._getBackportTooltipData (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__canChangeVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__isAmmunitionPanelDisabled (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__onKickedFromPrebattle (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__onItemUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter.getSlotSelectionObserver (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__onVehicleChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__onPrebattleLeft (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__onDoLeaveAction (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._STATES_OBSERVER (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__createVehicleItem (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__onPanelSlotSelect (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__onMembersUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LoadoutPresenter._LoadoutPresenter__isNewSetupLayoutIndexValid (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter._TeaserPresenter__onTeaserReceived (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter._TeaserPresenter__onImageLoaded (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter._TeaserPresenter__clear (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter._TeaserPresenter__onClose (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter._TeaserPresenter__prepareData (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.TeaserPresenter._TeaserPresenter__onClick (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HANGAR_LOADING_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter.cameraController (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onNavigate (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanging (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__initMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPlatoonMembersUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._getDailyXPFactor (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__isVehicleProBoosted (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onVehicleClientStateChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__getVehicleStatus (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__fillVehicles (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__updateVehicles (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onBPVehiclesPointsUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__convertToStatisticsModel (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onRestBonusUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._getMaxBpScore (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPrbSwitch (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onWotPlusDataChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onUpdateVehicles (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter._PetObjectTooltipPresenter__getTooltipToShow (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverInEvent (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverOutEvent (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.RandomHangar - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.RandomHangar - **INHERITS** -> gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.RandomHangar - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.RandomHangar._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.RandomHangar - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.RandomHangar._RandomHangar__createSelectableLogic (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.RandomHangar - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.RandomHangar._onShown (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.RandomHangar - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.RandomHangar._RandomHangar__app (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.RandomHangar - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.RandomHangar._initializeRouter (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.RandomHangar - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.RandomHangar.getRouterModel (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.RandomHangar - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.RandomHangar._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.RandomHangar - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.RandomHangar._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.RandomHangar - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.RandomHangar._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.RandomHangar - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.RandomHangar._onHidden (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.RandomHangar - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.RandomHangar._subscribe (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.RandomHangar - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.RandomHangar.blur (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.RandomHangar - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.RandomHangar._RandomHangar__escapeHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HangarSettingsModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.HangarSettingsModel - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.HangarSettingsModel.allVehicles (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.HangarSettingsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HangarSettingsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HangarSettingsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HangarSettingsModel.getAllVehiclesType (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.Milestones - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.Milestones - **INHERITS** -> gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.Milestones - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.Milestones._member_type_ (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onSaveFilter (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertSection (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselSettingsChange (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselTypeChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateCarousel (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onResetFilter (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider._generateMappings (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertToModel (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehicleFiltersDataProvider._getBaseSpecialSection (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.impl.lobby.hangar.random.random_hangar - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter._DynamicEconomicsPresenter__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.DynamicEconomicsPresenter._DynamicEconomicsPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.RouterModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.RouterModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.RouterModel.getParams (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.RouterModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.RouterModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.RouterModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.RouterModel.setRoute (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.RouterModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.RouterModel.getRoute (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.RouterModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.RouterModel.setParams (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.RandomHangarBlur - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.RandomHangarBlur - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.RandomHangarBlur.enable (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.RandomHangarBlur - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.RandomHangarBlur._RandomHangarBlur__handleSpaceChange (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.RandomHangarBlur - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.RandomHangarBlur.init (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.RandomHangarBlur - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.RandomHangarBlur.disable (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.RandomHangarBlur - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.RandomHangarBlur.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__onVehicleChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._createTankmanModel (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__addSkills (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__updateCrewModel (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__addPerkModel (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__setCommanderBonus (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__onToggleAcceleratedTraining (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__getPerkState (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__buildConfirmationMessage (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__onWotPlusStatusChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__onOpenCrew (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__calcVehicleBonusDetails (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__getVehicleCrewBoosters (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__onCacheResync (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._getCrewPanelState (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__updateAcceleratedTraining (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__setBrotherhoodBonus (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__onToggleIntensiveTraining (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__getIdleCrewState (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__onAccelerateCrewTrainingConfirmed (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__addBonusSkills (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__isTankmanTrainedForVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__createVehicleBonusDetail (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__findLessMasteredTman (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__calcOptDeviceBonuses (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__onOpenBarracks (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__onDogMoreInfoClick (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__addMajorSkills (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__setEquipmentsBonuses (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__idleCrewXPUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__updateIntensiveTraining (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.CrewPresenter._CrewPresenter__calcVehicleBooster (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.AccountStyles - **INHERITS** -> gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.AccountStyles - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.AccountStyles._AccountStyles__updateCriteria (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.AccountStyles - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.AccountStyles._AccountStyles__onCacheResync (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.AccountStyles - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.AccountStyles.vehiclesWith3DStyles (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.AccountStyles - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.AccountStyles.criteria (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.AccountStyles - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.AccountStyles.initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.AccountStyles - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.AccountStyles.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.AccountStyles - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.AccountStyles.recalculate (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.SpaceInteractionPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.SpaceInteractionPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.SpaceInteractionPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.SpaceInteractionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.SpaceInteractionPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.SpaceInteractionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.SpaceInteractionPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.SpaceInteractionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.SpaceInteractionPresenter._onMoveSpace (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.SpaceInteractionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.SpaceInteractionPresenter._highlight3DEntityAndShowTT (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.SpaceInteractionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.SpaceInteractionPresenter.onHighlight3DEntity (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.SpaceInteractionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.SpaceInteractionPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.SpaceInteractionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.SpaceInteractionPresenter._fade3DEntityAndHideTT (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.SpaceInteractionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.SpaceInteractionPresenter.onFade3DEntity (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.SpaceInteractionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.SpaceInteractionPresenter._onCursorOver3DScene (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter._LootboxEntryPointPresenter__showMain (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter._LootboxEntryPointPresenter__updateTime (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter._LootboxEntryPointPresenter__fillEventInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter._LootboxEntryPointPresenter__getEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onAvailabilityChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter._LootboxEntryPointPresenter__getEventExpireTime (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter._LootboxEntryPointPresenter__updateBoxesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onLootBoxesStatusChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onBoxesCountChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.SettingsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.SettingsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.SettingsPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.SettingsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.SettingsPresenter._SettingsPresenter__onUpdateSetting (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.SettingsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.SettingsPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.SettingsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.SettingsPresenter._SettingsPresenter__Any (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.SettingsPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.SettingsPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.SettingsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.SettingsPresenter._SettingsPresenter__fillModel (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.SettingsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.SettingsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.SettingsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.SettingsPresenter._SettingsPresenter__onAccountSettingsUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.IOffersBannerController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.IOffersBannerController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.IOffersBannerController.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.IOffersBannerController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.IOffersBannerController.showBanners (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.IOffersBannerController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.IOffersBannerController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.IOffersBannerController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.IOffersBannerController.init (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.IOffersBannerController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.IOffersBannerController.hideBanners (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ManageableVehiclePlaylistsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.ManageableVehiclePlaylistsPresenter - **INHERITS** -> gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.ManageableVehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ManageableVehiclePlaylistsPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ManageableVehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ManageableVehiclePlaylistsPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ManageableVehiclePlaylistsPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.ManageableVehiclePlaylistsPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.ManageableVehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__onClose (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ManageableVehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ManageableVehiclePlaylistsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ManageableVehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ManageableVehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__handleContextMenuClicked (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.ManageableVehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__onSelectVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.random.random_hangar.HangarSelectableLogic - **INHERITS** -> hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HangarSelectableLogic._HangarSelectableLogic__onMouseEnter (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HangarSelectableLogic._onMouseEnter (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HangarSelectableLogic.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HangarSelectableLogic._onMouseDown (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HangarSelectableLogic._HangarSelectableLogic__highlight3DEntity (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HangarSelectableLogic._onNotifyCursorOver3dScene (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HangarSelectableLogic.init (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HangarSelectableLogic._HangarSelectableLogic__fade3DEntity (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HangarSelectableLogic._filterEntity (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HangarSelectableLogic._onMouseUp (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.HangarSelectableLogic._onMouseExit (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onOpenDeleteConfirm (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDiscardAndExit (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showDeleteConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onCreatePlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showImportConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDeletePlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__performPlaylistCreation (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDirtyEditFlagChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__goBack (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onModifiedPlaylistDiscarded (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onSavePlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter._getSelectedID (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onEnabledStatusChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onOpenImportConfirm (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDirtyClean (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter._setSelectedID (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showParamDialog (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onGoToAboutVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onSelectPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__closeDialog (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__refillModel (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__performPlaylistDeletion (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onModifyPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onPlaylistSaved (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter - **INHERITS** -> gui.shared.view_helpers.emblems.ClanEmblemsHelper (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter._MainMenuPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter._MainMenuPresenter__requestClanEmblem (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter._MainMenuPresenter__clansMenuItemExists (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter._MainMenuPresenter__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter.onClanEmblem32x32Received (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter._navigateTo (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.MainMenuPresenter._MainMenuPresenter__removeClanIconFromMemory (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter._addChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter._updateSlides (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter.slides (Runtime property descriptor)
- gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter._UserMissionsPresenter__removeGroup (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter._updateSelectedSlide (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter._UserMissionsPresenter__onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter._addPlugin (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter._removeChild (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter._onHidePlugin (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter._addChild (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter._onSlideChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter._onShowPlugin (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter._updatePlugins (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter._onGroupVisibilityChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter._WIDGET_ALIAS (Runtime class dictionary)
- gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.random_hangar.UserMissionsPresenter._getChildComponents (Runtime class dictionary)