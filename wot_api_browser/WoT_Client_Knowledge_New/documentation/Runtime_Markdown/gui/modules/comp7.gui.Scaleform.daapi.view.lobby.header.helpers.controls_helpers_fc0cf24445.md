# comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers
- **Objects:** 133
- **Updated:** 2026-12-02 10:58:01

## Objects

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "Comp7LobbyFooter", 
    "Comp7LobbyHeader", 
    "Comp7LobbyHeaderHelper", 
    "DefaultLobbyHeaderHelper", 
    "IComp7Controller", 
    "IPlatoonController", 
    "PRE_QUEUE_RESTRICTION", 
    "R", 
    "absolute_import", 
    "dependency", 
    "getComp7FightBtnTooltipData", 
    "int2roman", 
    "typing"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyFooter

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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyFooter._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyFooter"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeader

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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeader._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeader"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_Comp7LobbyHeaderHelper__comp7Controller", 
    "_Comp7LobbyHeaderHelper__platoonController", 
    "_getDisabledFightTooltipData", 
    "_getOutSquadTooltipData", 
    "getFooterType", 
    "getHeaderType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper._getDisabledFightTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbValidation, isInSquad)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper._getOutSquadTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbValidation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper.getFooterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper.getHeaderType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper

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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getCommonFightTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getDisabledFightTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbValidation, isInSquad)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getInSquadTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getLobbyHeaderSuitableTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getOutSquadTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbValidation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFightControlTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbValidation, isInSquad, isFightBtnDisabled, isNavigationEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFooterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getHeaderType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getSquadControlTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbValidation, isInSquad)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller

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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController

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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.PRE_QUEUE_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BAN_IS_SET", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_NO_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MODE_IS_IN_PREANNOUNCE", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "MODE_SEASON_ENDED", 
    "QUALIFICATION_RESULTS_PROCESSING", 
    "UNDEFINED", 
    "VEHICLE_LIMITS", 
    "VEHICLE_WILL_BE_UNLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.R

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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.getComp7FightBtnTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (result, isInSquad)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper.getHeaderType (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper.getFooterType (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper._getOutSquadTooltipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.ILobbyHeaderControlsHelper (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFightControlTooltipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getSquadControlTooltipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getHeaderType (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFooterType (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getInSquadTooltipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getLobbyHeaderSuitableTypes (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getCommonFightTooltipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getOutSquadTooltipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInCoolDown (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPrbEntity (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInSearch (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getSquadManStates (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.canStartSearch (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.cancelSearch (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.createPlatoon (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.destroyUI (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.leavePlatoon (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInQueue (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.startSearch (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getChannelController (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPopoverParams (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.setPopoverParams (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInPlatoon (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPermissions (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getFunctionalState (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getQueueType (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.PRE_QUEUE_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyFooter - **INHERITS** -> gui.impl.lobby.page.lobby_footer.LobbyFooter (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyFooter - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyFooter._initChildren (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeader - **INHERITS** -> gui.impl.lobby.page.lobby_header.LobbyHeader (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeader - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeader._getChildComponents (Runtime class dictionary)