# comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view
- **Objects:** 148
- **Updated:** 2026-12-02 10:58:21

## Objects

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/platoon/view/comp7_platoon_welcome_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "Comp7WelcomeView", 
    "IComp7Controller", 
    "IPlatoonController", 
    "QUEUE_TYPE", 
    "R", 
    "SELECTOR_BATTLE_TYPES", 
    "SquadBonusTooltipContent", 
    "WelcomeView", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "comp7_prb_helpers", 
    "dependency", 
    "getPlatoonBonusState", 
    "logging", 
    "strButtons"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_Comp7WelcomeView__comp7Ctrl", 
    "_Comp7WelcomeView__onCreateForSeven", 
    "_Comp7WelcomeView__onCreateForTwo", 
    "_Comp7WelcomeView__platoonCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_initButtons", 
    "_removeListeners", 
    "_setBattleTypeRelatedProps", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView._Comp7WelcomeView__onCreateForSeven

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView._Comp7WelcomeView__onCreateForTwo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView._initButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView._setBattleTypeRelatedProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Platform and System Integration

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Store and Purchases

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases, Vehicles

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController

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

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Security and Validation

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.QUEUE_TYPE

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

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.R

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

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SELECTOR_BATTLE_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SELECTOR_BATTLE_TYPES._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SELECTOR_BATTLE_TYPES"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SquadBonusTooltipContent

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

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SquadBonusTooltipContent._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SquadBonusTooltipContent"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SquadBonusTooltipContent.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SquadBonusTooltipContent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView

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

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._WelcomeView__onAvailableTiersForSearchChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._WelcomeView__onCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._WelcomeView__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._WelcomeView__showSettingsCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Resources and Configuration

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._WelcomeView__updateFindButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._initButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._onFind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._onOutsideClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._setBattleTypeRelatedProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._viewModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView.hideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.getPlatoonBonusState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.strButtons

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

## Relationships

- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isInCoolDown (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getPrbEntity (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isInSearch (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getSquadManStates (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.canStartSearch (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.cancelSearch (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.createPlatoon (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.destroyUI (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.leavePlatoon (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isInQueue (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.startSearch (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getChannelController (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getPopoverParams (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.setPopoverParams (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isInPlatoon (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getPermissions (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getFunctionalState (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getQueueType (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view - **IMPORTS** -> comp7.gui.prb_control.entities.comp7_prb_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SELECTOR_BATTLE_TYPES - **INHERITS** -> gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SELECTOR_BATTLE_TYPES - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SELECTOR_BATTLE_TYPES - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SELECTOR_BATTLE_TYPES._const_type (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._WelcomeView__onAvailableTiersForSearchChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._initButtons (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView.update (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._removeListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._addListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView.getPrbEntityType (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView.hideSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._setBattleTypeRelatedProps (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._WelcomeView__onCreate (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._viewModelClass (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._onFind (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._WelcomeView__updateFindButton (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._WelcomeView__showSettingsCallback (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._onOutsideClick (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._WelcomeView__onServerSettingsChange (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SquadBonusTooltipContent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SquadBonusTooltipContent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SquadBonusTooltipContent._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SquadBonusTooltipContent - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SquadBonusTooltipContent.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView - **INHERITS** -> gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView._setBattleTypeRelatedProps (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView._Comp7WelcomeView__onCreateForTwo (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView._removeListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView._addListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView._initButtons (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView._Comp7WelcomeView__onCreateForSeven (Runtime class dictionary)