# comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view
- **Objects:** 107
- **Updated:** 2026-12-02 10:58:44

## Objects

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/platoon/view/comp7_light_platoon_welcome_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "Comp7LightWelcomeView", 
    "IComp7LightController", 
    "IPlatoonController", 
    "QUEUE_TYPE", 
    "R", 
    "SELECTOR_BATTLE_TYPES", 
    "SquadBonusTooltipContent", 
    "WelcomeView", 
    "absolute_import", 
    "backport", 
    "comp7_light_prb_helpers", 
    "dependency", 
    "getPlatoonBonusState"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_Comp7LightWelcomeView__comp7LightController", 
    "_Comp7LightWelcomeView__onCreateForSeven", 
    "_Comp7LightWelcomeView__onCreateForTwo", 
    "_Comp7LightWelcomeView__platoonController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_initButtons", 
    "_layoutID", 
    "_removeListeners", 
    "_setBattleTypeRelatedProps", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView._Comp7LightWelcomeView__onCreateForSeven

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView._Comp7LightWelcomeView__onCreateForTwo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView._initButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView._setBattleTypeRelatedProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases, Vehicles

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Security and Validation

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SELECTOR_BATTLE_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SELECTOR_BATTLE_TYPES._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SELECTOR_BATTLE_TYPES"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SquadBonusTooltipContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_SquadBonusTooltipContent__eventsCache", 
    "_SquadBonusTooltipContent__hangarGuiCtrl", 
    "_SquadBonusTooltipContent__lobbyContext", 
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

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SquadBonusTooltipContent._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SquadBonusTooltipContent"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SquadBonusTooltipContent.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SquadBonusTooltipContent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_WelcomeView__lobbyContext", 
    "_WelcomeView__onAvailableTiersForSearchChanged", 
    "_WelcomeView__onCreate", 
    "_WelcomeView__onServerSettingsChange", 
    "_WelcomeView__platoonCtrl", 
    "_WelcomeView__showSettingsCallback", 
    "_WelcomeView__updateFindButton", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_finalize", 
    "_initButtons", 
    "_layoutID", 
    "_onFind", 
    "_onLoading", 
    "_onOutsideClick", 
    "_removeListeners", 
    "_setBattleTypeRelatedProps", 
    "_viewModelClass", 
    "createToolTipContent", 
    "getPrbEntityType", 
    "hideSettings", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._WelcomeView__onAvailableTiersForSearchChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._WelcomeView__onCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._WelcomeView__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._WelcomeView__showSettingsCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Resources and Configuration

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._WelcomeView__updateFindButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._initButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._onFind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._onOutsideClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._setBattleTypeRelatedProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._viewModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView.hideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.getPlatoonBonusState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView - **INHERITS** -> gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView._setBattleTypeRelatedProps (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView._initButtons (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView._removeListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView._addListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView._Comp7LightWelcomeView__onCreateForTwo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView._Comp7LightWelcomeView__onCreateForSeven (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view - **IMPORTS** -> comp7_light.gui.prb_control.entities.comp7_light_prb_helpers (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isInCoolDown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getPrbEntity (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isInSearch (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getSquadManStates (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.canStartSearch (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.cancelSearch (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.createPlatoon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.destroyUI (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.leavePlatoon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isInQueue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.startSearch (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getChannelController (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getPopoverParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.setPopoverParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isInPlatoon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getPermissions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getFunctionalState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getQueueType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SquadBonusTooltipContent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SquadBonusTooltipContent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SquadBonusTooltipContent._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SquadBonusTooltipContent - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SquadBonusTooltipContent.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._WelcomeView__onAvailableTiersForSearchChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._initButtons (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView.update (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._removeListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._addListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView.getPrbEntityType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView.hideSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._setBattleTypeRelatedProps (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._WelcomeView__onCreate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._viewModelClass (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._onFind (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._WelcomeView__updateFindButton (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._WelcomeView__showSettingsCallback (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._onOutsideClick (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._WelcomeView__onServerSettingsChange (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SELECTOR_BATTLE_TYPES - **INHERITS** -> gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SELECTOR_BATTLE_TYPES - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SELECTOR_BATTLE_TYPES - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SELECTOR_BATTLE_TYPES._const_type (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getRoleEquipment (Runtime class dictionary)