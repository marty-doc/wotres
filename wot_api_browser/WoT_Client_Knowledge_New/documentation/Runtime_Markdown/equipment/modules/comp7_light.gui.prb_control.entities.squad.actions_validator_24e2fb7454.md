# comp7_light.gui.prb_control.entities.squad.actions_validator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_light.gui.prb_control.entities.squad.actions_validator
- **Objects:** 120
- **Updated:** 2026-12-02 10:58:46

## Objects

### comp7_light.gui.prb_control.entities.squad.actions_validator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/prb_control/entities/squad/actions_validator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BATTLE_MODE_VEH_TAGS_EXCEPT_COMP7_LIGHT", 
    "BaseActionsValidator", 
    "CommanderValidator", 
    "Comp7LightSquadActionsValidator", 
    "IComp7LightController", 
    "IPlatoonController", 
    "IS_DEVELOPMENT", 
    "PrimeTimeStatus", 
    "SquadActionsValidator", 
    "SquadVehiclesValidator", 
    "UNIT_RESTRICTION", 
    "UnitPlayerValidator", 
    "UnitSlotsValidator", 
    "ValidationResult", 
    "_Comp7LightModeStatusValidator", 
    "_Comp7LightPlayerValidator", 
    "_Comp7LightSlotValidator", 
    "_Comp7LightVehiclesValidator", 
    "_PrimeTimeValidator", 
    "_UnitSlotsValidator", 
    "absolute_import", 
    "dependency", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_validate", 
    "addValidator", 
    "addWarning", 
    "removeValidator", 
    "removeWarning"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Security and Validation

### comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.addValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.addWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.removeValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.removeWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_isEnabled", 
    "_validate", 
    "canPlayerDoAction"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator._isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator"
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator"
}

**Additional Topics:** User Interface, Security and Validation

### comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator"
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.CommanderValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_isEnabled"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator"
  ]
}

**Additional Topics:** Crew and Skills, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.CommanderValidator._isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.CommanderValidator"
}

**Additional Topics:** Crew and Skills, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_createPlayerValidator", 
    "_createSlotsValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator._createPlayerValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator"
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator._createSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator"
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator"
}

**Additional Topics:** User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController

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

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController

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

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Security and Validation

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.PrimeTimeStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_createLevelsValidator", 
    "_createSlotsValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createLevelsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator"
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator"
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator"
}

**Additional Topics:** User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getVehiclesInfo"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator"
  ]
}

**Additional Topics:** User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator"
}

**Additional Topics:** User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.actions_validator.UNIT_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "BAN_IS_SET", 
    "COMMANDER_VEHICLE_NOT_SELECTED", 
    "CURFEW", 
    "FORT_DISABLED", 
    "HAS_FROZEN_VEHICLES", 
    "INVALID_TOTAL_LEVEL", 
    "IS_IN_ARENA", 
    "IS_IN_IDLE", 
    "IS_IN_PRE_ARENA", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MAX_TOTAL_LEVEL", 
    "MIN_SLOTS", 
    "MIN_TOTAL_LEVEL", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "NEED_PLAYERS_SEARCH", 
    "NOT_IN_SLOT", 
    "NOT_READY_IN_SLOTS", 
    "PLAY_LIMITS_IS_ACTIVE", 
    "RANK_RESTRICTION", 
    "ROTATION_GROUP_LOCKED", 
    "UNDEFINED", 
    "UNIT_INACTIVE_PERIPHERY_BATTLE", 
    "UNIT_INACTIVE_PERIPHERY_SORTIE", 
    "UNIT_INACTIVE_PERIPHERY_UNDEF", 
    "UNIT_IS_FULL", 
    "UNIT_IS_IN_PLAYERS_MATCHING", 
    "UNIT_IS_LOCKED", 
    "UNIT_MAINTENANCE", 
    "UNIT_MIN_CLAN_MEMBERS", 
    "UNIT_NOT_FULL", 
    "UNIT_WAITINGFORDATA", 
    "UNIT_WILL_SEARCH_PLAYERS", 
    "UNIT_WRONG_DATA", 
    "UNSUITABLE_VEHICLE", 
    "VEHICLES_GROUP_IS_FULL", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CREW_NOT_FULL", 
    "VEHICLE_INVALID_LEVEL", 
    "VEHICLE_IS_IN_BATTLE", 
    "VEHICLE_LIMITS", 
    "VEHICLE_NOT_SELECTED", 
    "VEHICLE_NOT_VALID", 
    "VEHICLE_NOT_VALID_FOR_EVENT", 
    "VEHICLE_RENT_IS_OVER", 
    "VEHICLE_WRONG_MODE", 
    "XP_PENALTY_VEHICLE_LEVELS", 
    "ZERO_TOTAL_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.UnitPlayerValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.UnitPlayerValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.UnitPlayerValidator"
}

**Additional Topics:** User Interface, Security and Validation

### comp7_light.gui.prb_control.entities.squad.actions_validator.UnitSlotsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.CommanderValidator"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator.UnitSlotsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.UnitSlotsValidator"
}

**Additional Topics:** User Interface, Security and Validation

### comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ValidationResult(isValid, restriction, ctx)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "isValid", 
    "restriction"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Security and Validation

### comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ValidationResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ValidationResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult.restriction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightModeStatusValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_Comp7LightModeStatusValidator__isModeOfflineForPlayer", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightModeStatusValidator._Comp7LightModeStatusValidator__isModeOfflineForPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightModeStatusValidator"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightModeStatusValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightModeStatusValidator"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Security and Validation

### comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightPlayerValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_Comp7LightPlayerValidator__comp7LightController", 
    "_Comp7LightPlayerValidator__platoonController", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitPlayerValidator"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightPlayerValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightPlayerValidator"
}

**Additional Topics:** User Interface, Security and Validation

### comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightSlotValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.CommanderValidator"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightSlotValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightSlotValidator"
}

**Additional Topics:** User Interface, Security and Validation

### comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightVehiclesValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator"
  ]
}

**Additional Topics:** User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.actions_validator._PrimeTimeValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.CommanderValidator"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator._PrimeTimeValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator._PrimeTimeValidator"
}

**Additional Topics:** User Interface, Security and Validation

### comp7_light.gui.prb_control.entities.squad.actions_validator._UnitSlotsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitSlotsValidator"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.squad.actions_validator._UnitSlotsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator._UnitSlotsValidator"
}

**Additional Topics:** User Interface, Security and Validation

### comp7_light.gui.prb_control.entities.squad.actions_validator.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createLevelsValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInCoolDown (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPrbEntity (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInSearch (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getSquadManStates (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.canStartSearch (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.cancelSearch (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.createPlatoon (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.destroyUI (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.leavePlatoon (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInQueue (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.startSearch (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getChannelController (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPopoverParams (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.setPopoverParams (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInPlatoon (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPermissions (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getFunctionalState (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getQueueType (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightPlayerValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.UnitPlayerValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightPlayerValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightPlayerValidator._validate (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.UnitSlotsValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.CommanderValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.UnitSlotsValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.UnitSlotsValidator._validate (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightSlotValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.CommanderValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightSlotValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightSlotValidator._validate (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightModeStatusValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightModeStatusValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightModeStatusValidator._validate (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightModeStatusValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightModeStatusValidator._Comp7LightModeStatusValidator__isModeOfflineForPlayer (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.UNIT_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult._make (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult._replace (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator - **INHERITS** -> gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator._createPlayerValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator._UnitSlotsValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.UnitSlotsValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator._UnitSlotsValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator._UnitSlotsValidator._validate (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.UnitPlayerValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.UnitPlayerValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.UnitPlayerValidator._validate (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator._PrimeTimeValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.CommanderValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator._PrimeTimeValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator._PrimeTimeValidator._validate (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.CommanderValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.CommanderValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.CommanderValidator._isEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightVehiclesValidator - **INHERITS** -> gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo (Runtime class dictionary)