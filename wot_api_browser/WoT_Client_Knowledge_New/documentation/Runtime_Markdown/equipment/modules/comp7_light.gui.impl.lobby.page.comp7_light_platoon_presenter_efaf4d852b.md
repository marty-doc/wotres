# comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter
- **Objects:** 99
- **Updated:** 2026-12-02 10:58:44

## Objects

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/page/comp7_light_platoon_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "Comp7LightPlatoonPresenter", 
    "IComp7LightController", 
    "IPlatoonController", 
    "PlatoonPresenter", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_Comp7LightPlatoonPresenter__comp7LightController", 
    "_Comp7LightPlatoonPresenter__platoonController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_initialize", 
    "_onInventoryUpdate"
  ], 
  "bases": [
    "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter._onInventoryUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Security and Validation

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_PlatoonPresenter__appLoader", 
    "_PlatoonPresenter__getPlayerIndex", 
    "_PlatoonPresenter__getTooltip", 
    "_PlatoonPresenter__hangarGuiCtrl", 
    "_PlatoonPresenter__isNotAllowedQueueType", 
    "_PlatoonPresenter__onUpdatePrbControls", 
    "_PlatoonPresenter__platoonCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_initialize", 
    "_onInPlatoonAction", 
    "_onLoading", 
    "_onUpdatePlatoon", 
    "createPopOver", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "onPrbEntitySwitched", 
    "onUnitSizeChanged", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._PlatoonPresenter__getPlayerIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._PlatoonPresenter__getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extendedSquadInfoVo, isInSquad)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._PlatoonPresenter__isNotAllowedQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._PlatoonPresenter__onUpdatePrbControls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._onInPlatoonAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._onUpdatePlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onArenaJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Battle Logic, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onEnqueueError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Battle Logic, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onUnitSizeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Client-Server Communication, User Interface

## Relationships

- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._getListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._PlatoonPresenter__onUpdatePrbControls (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.createPopOver (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onArenaJoinFailure (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onUnitSizeChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._onInPlatoonAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._PlatoonPresenter__isNotAllowedQueueType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onKickedFromArena (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onKickedFromQueue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._PlatoonPresenter__getPlayerIndex (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._onUpdatePlatoon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onEnqueueError (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onEnqueued (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onPrbEntitySwitched (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._PlatoonPresenter__getTooltip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onDequeued (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter - **INHERITS** -> gui.impl.lobby.page.platoon_presenter.PlatoonPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter._onInventoryUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isInCoolDown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getPrbEntity (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isInSearch (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getSquadManStates (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.canStartSearch (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.cancelSearch (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.createPlatoon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.destroyUI (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.leavePlatoon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isInQueue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.startSearch (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getChannelController (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getPopoverParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.setPopoverParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isInPlatoon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getPermissions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getFunctionalState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getQueueType (Runtime class dictionary)