# comp7.gui.Scaleform.daapi.view.lobby.battle_queue

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.Scaleform.daapi.view.lobby.battle_queue
- **Objects:** 80
- **Updated:** 2026-12-02 10:58:00

## Objects

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/battle_queue.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "Comp7QueueProvider", 
    "IComp7Controller", 
    "R", 
    "RandomQueueProvider", 
    "SeasonName", 
    "absolute_import", 
    "backport", 
    "comp7_core_model_helpers", 
    "comp7_i18n_helpers", 
    "comp7_shared", 
    "constants", 
    "dependency"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_Comp7QueueProvider__comp7Controller", 
    "_Comp7QueueProvider__getRankData", 
    "additionalInfo", 
    "getIconPath", 
    "getLayoutStr", 
    "getTankIcon", 
    "getTankInfoLabel", 
    "getTankName", 
    "needAdditionalInfo", 
    "processQueueInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.RandomQueueProvider"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider._Comp7QueueProvider__getRankData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankName, playersCount, isHighlight)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider.additionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider.getIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iconlabel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider.getLayoutStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider.getTankIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider.getTankInfoLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider.getTankName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider.needAdditionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider.processQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller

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

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.R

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

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_createCommonPlayerString", 
    "_isStartButtonDisplayed", 
    "additionalInfo", 
    "needAdditionalInfo", 
    "processQueueInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.QueueProvider"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider._createCommonPlayerString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider._isStartButtonDisplayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vClasses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider.additionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider.needAdditionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider.processQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider"
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.SeasonName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FIRST", 
    "SECOND", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.battle_queue.SeasonName._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.battle_queue.SeasonName"
}

## Relationships

- comp7.gui.Scaleform.daapi.view.lobby.battle_queue - **IMPORTS** -> comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers (Runtime module namespace reference)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue - **IMPORTS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers (Runtime module namespace reference)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue - **IMPORTS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared (Runtime module namespace reference)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider - **INHERITS** -> gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.QueueProvider (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider.needAdditionalInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider.processQueueInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider._createCommonPlayerString (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider.additionalInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider._isStartButtonDisplayed (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.SeasonName - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.SeasonName - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.SeasonName._member_type_ (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider - **INHERITS** -> gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.RandomQueueProvider (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider._Comp7QueueProvider__getRankData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider.processQueueInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider.getIconPath (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider.getTankInfoLabel (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider.getLayoutStr (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider.needAdditionalInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider.getTankIcon (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider.getTankName (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7QueueProvider.additionalInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.battle_queue - **IMPORTS** -> constants (Runtime module namespace reference)