# comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view
- **Objects:** 95
- **Updated:** 2026-12-02 10:58:34

## Objects

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/comp7_core/gui/impl/lobby/tooltips/comp7_core_modifiers_tooltip_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "Comp7CoreModifiersDataProvider", 
    "Comp7CoreModifiersTooltipView", 
    "Comp7CoreSubModifiers", 
    "IComp7Controller", 
    "ModifiersDomainTooltipView", 
    "ModifiersTooltipModel", 
    "R", 
    "SubModeModifiers", 
    "absolute_import", 
    "dependency", 
    "packModifierModel"
  ]
}

**Additional Topics:** User Interface

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_domain", 
    "_readClientDomain", 
    "isHiddenModifier"
  ], 
  "bases": [
    "battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider"
  ]
}

**Additional Topics:** User Interface

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersDataProvider._readClientDomain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modifier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersDataProvider"
}

**Additional Topics:** User Interface, Client-Server Communication

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersDataProvider.isHiddenModifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersDataProvider"
}

**Additional Topics:** User Interface

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_Comp7CoreModifiersTooltipView__comp7Controller", 
    "_Comp7CoreModifiersTooltipView__subModesProvider", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_invalidateSubModes", 
    "getModifiersDataProvider"
  ], 
  "bases": [
    "battle_modifiers.gui.impl.lobby.tooltips.modifiers_domain_tooltip_view.ModifiersDomainTooltipView"
  ]
}

**Additional Topics:** User Interface

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersTooltipView._invalidateSubModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Security and Validation

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersTooltipView.getModifiersDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersTooltipView"
}

**Additional Topics:** User Interface

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreSubModifiers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_Comp7CoreSubModifiers__subModesProviders", 
    "providers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreSubModifiers.providers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreSubModifiers"
}

**Additional Topics:** User Interface

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Resources and Configuration

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components, Platform and System Integration

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Crew and Skills, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Crew and Skills, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication, Store and Purchases

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Store and Purchases, Vehicles

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_ModifiersDomainTooltipView__invalidateModifiers", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_invalidateSubModes", 
    "_modifiersDomain", 
    "_onLoading", 
    "getModifiersDataProvider", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView._ModifiersDomainTooltipView__invalidateModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView"
}

**Additional Topics:** User Interface, Security and Validation

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView"
}

**Additional Topics:** User Interface

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView._invalidateSubModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Security and Validation

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView"
}

**Additional Topics:** User Interface

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView.getModifiersDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView"
}

**Additional Topics:** User Interface

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getModifiers", 
    "getModifiersDomain", 
    "getModifiersType", 
    "getSubModesModifiers", 
    "getSubModesModifiersType", 
    "setModifiers", 
    "setModifiersDomain", 
    "setSubModesModifiers"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.getModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.getModifiersDomain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.getModifiersType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.getSubModesModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.getSubModesModifiersType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.setModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.setModifiersDomain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.setSubModesModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.R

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

**Additional Topics:** User Interface, XML and Game Configuration, Resources and Configuration

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getModeName", 
    "getModifiers", 
    "getModifiersType", 
    "setModeName", 
    "setModifiers"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers.getModeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers.getModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers.getModifiersType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers.setModeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers.setModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.packModifierModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modifier)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

## Relationships

- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreSubModifiers - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreSubModifiers - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreSubModifiers.providers (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView._finalize (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView._onLoading (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView.viewModel (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView._invalidateSubModes (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView._ModifiersDomainTooltipView__invalidateModifiers (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView.getModifiersDataProvider (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers.setModeName (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers.setModifiers (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers._initialize (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers.getModifiersType (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers.getModeName (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers.getModifiers (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.subModes (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.rating (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.bans (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isElite (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.progression (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isOffline (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getViewData (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.banDuration (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isBanned (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersTooltipView - **INHERITS** -> battle_modifiers.gui.impl.lobby.tooltips.modifiers_domain_tooltip_view.ModifiersDomainTooltipView (Runtime class __bases__)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersTooltipView - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersTooltipView._invalidateSubModes (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersTooltipView - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersTooltipView.getModifiersDataProvider (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.setModifiersDomain (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.setModifiers (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel._initialize (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.getModifiers (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.getModifiersType (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.getSubModesModifiers (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.setSubModesModifiers (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.getModifiersDomain (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.getSubModesModifiersType (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersDataProvider - **INHERITS** -> battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider (Runtime class __bases__)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersDataProvider - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersDataProvider.isHiddenModifier (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersDataProvider - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersDataProvider._readClientDomain (Runtime class dictionary)