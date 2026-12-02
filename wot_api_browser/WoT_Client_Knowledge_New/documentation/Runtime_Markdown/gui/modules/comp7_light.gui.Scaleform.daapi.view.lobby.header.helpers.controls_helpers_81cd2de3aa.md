# comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers
- **Objects:** 93
- **Updated:** 2026-12-02 10:58:36

## Objects

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "Comp7LightLobbyFooter", 
    "Comp7LightLobbyHeader", 
    "Comp7LightLobbyHeaderHelper", 
    "DefaultLobbyHeaderHelper", 
    "IComp7LightController", 
    "IPlatoonController", 
    "R", 
    "absolute_import", 
    "dependency", 
    "getComp7LightFightBtnTooltipData", 
    "int2roman", 
    "typing"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyFooter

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
    "_initChildren"
  ], 
  "bases": [
    "gui.impl.lobby.page.lobby_footer.LobbyFooter"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyFooter._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyFooter"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeader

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
    "_getChildComponents"
  ], 
  "bases": [
    "gui.impl.lobby.page.lobby_header.LobbyHeader"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeader._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeader"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_Comp7LightLobbyHeaderHelper__comp7LightController", 
    "_Comp7LightLobbyHeaderHelper__platoonController", 
    "_getDisabledFightTooltipData", 
    "_getOutSquadTooltipData", 
    "getFooterType", 
    "getHeaderType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper._getDisabledFightTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbValidation, isInSquad)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper._getOutSquadTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbValidation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper.getFooterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper.getHeaderType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_IN_SQUAD_TOOLTIP_KEY", 
    "_OUT_SQUAD_TOOLTIP_KEY", 
    "_getCommonFightTooltipData", 
    "_getDisabledFightTooltipData", 
    "_getInSquadTooltipData", 
    "_getLobbyHeaderSuitableTypes", 
    "_getOutSquadTooltipData", 
    "getFightControlTooltipData", 
    "getFooterType", 
    "getHeaderType", 
    "getSquadControlTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.ILobbyHeaderControlsHelper"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getCommonFightTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getDisabledFightTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbValidation, isInSquad)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getInSquadTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getLobbyHeaderSuitableTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getOutSquadTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbValidation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFightControlTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbValidation, isInSquad, isFightBtnDisabled, isNavigationEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFooterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getHeaderType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getSquadControlTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbValidation, isInSquad)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController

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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController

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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.R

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

**Additional Topics:** XML and Game Configuration

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.getComp7LightFightBtnTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper.getHeaderType (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper.getFooterType (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper._getOutSquadTooltipData (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.ILobbyHeaderControlsHelper (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFightControlTooltipData (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getSquadControlTooltipData (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getHeaderType (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFooterType (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getInSquadTooltipData (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getLobbyHeaderSuitableTypes (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getCommonFightTooltipData (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getOutSquadTooltipData (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInCoolDown (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPrbEntity (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInSearch (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getSquadManStates (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.canStartSearch (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.cancelSearch (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.createPlatoon (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.destroyUI (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.leavePlatoon (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInQueue (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.startSearch (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getChannelController (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPopoverParams (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.setPopoverParams (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInPlatoon (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPermissions (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getFunctionalState (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getQueueType (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeader - **INHERITS** -> gui.impl.lobby.page.lobby_header.LobbyHeader (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeader - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeader._getChildComponents (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyFooter - **INHERITS** -> gui.impl.lobby.page.lobby_footer.LobbyFooter (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyFooter - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyFooter._initChildren (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getRoleEquipment (Runtime class dictionary)