# comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo
- **Objects:** 64
- **Updated:** 2026-12-02 10:58:02

## Objects

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/rally/action_button_state_vo.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "IComp7Controller", 
    "R", 
    "UNIT_RESTRICTION", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "unitRestrictionsGetter"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller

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

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.R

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

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.UNIT_RESTRICTION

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

### comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.unitRestrictionsGetter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.UNIT_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.IComp7Controller.isBanned (Runtime property descriptor)