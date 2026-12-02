# comp7.gui.impl.lobby.meta_view.meta_view_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.gui.impl.lobby.meta_view.meta_view_helper
- **Objects:** 84
- **Updated:** 2026-12-02 10:58:18

## Objects

### comp7.gui.impl.lobby.meta_view.meta_view_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_view_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "Division", 
    "IComp7Controller", 
    "Interval", 
    "ProgressionDivision", 
    "Rank", 
    "State", 
    "_logger", 
    "absolute_import", 
    "comp7_shared", 
    "dependency", 
    "getDivisionState", 
    "getEliteRank", 
    "getRankDivisions", 
    "logging", 
    "setCurrentProgressionIdx", 
    "setDivisionData", 
    "setProgressionItemData", 
    "setRankData", 
    "setRankItemData", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.meta_view.meta_view_helper.Division

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "A", 
    "B", 
    "C", 
    "D", 
    "E", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.meta_view.meta_view_helper.Division._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.Division"
}

**Additional Topics:** User Interface, Localization and Text

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller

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

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Crew and Skills, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Crew and Skills, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Store and Purchases, Vehicles

### comp7.gui.impl.lobby.meta_view.meta_view_helper.Interval

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "EMPTY", 
    "_Interval__compare"
  ], 
  "bases": [
    "intervals.Interval"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.meta_view.meta_view_helper.Interval._Interval__compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.Interval"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.meta_view.meta_view_helper.ProgressionDivision

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getName", 
    "getState", 
    "setName", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_view_helper.ProgressionDivision._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.ProgressionDivision"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_view_helper.ProgressionDivision.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.ProgressionDivision"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_view_helper.ProgressionDivision.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.ProgressionDivision"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_view_helper.ProgressionDivision.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.ProgressionDivision"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_view_helper.ProgressionDivision.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.ProgressionDivision"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_view_helper.Rank

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "FIFTH", 
    "FIRST", 
    "FOURTH", 
    "SECOND", 
    "SIXTH", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.meta_view.meta_view_helper.Rank._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.Rank"
}

**Additional Topics:** User Interface, Localization and Text

### comp7.gui.impl.lobby.meta_view.meta_view_helper.State

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ACHIEVED", 
    "CURRENT", 
    "INACTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.meta_view.meta_view_helper.State._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_view_helper.State"
}

**Additional Topics:** User Interface, Localization and Text

### comp7.gui.impl.lobby.meta_view.meta_view_helper._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### comp7.gui.impl.lobby.meta_view.meta_view_helper.getDivisionState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.meta_view.meta_view_helper.getEliteRank

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.meta_view.meta_view_helper.getRankDivisions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rank, ranksConfig)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.meta_view.meta_view_helper.setCurrentProgressionIdx

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_view_helper.setDivisionData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.meta_view.meta_view_helper.setProgressionItemData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemModel, parentModel, rankIdx, ranksConfig)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_view_helper.setRankData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemModel, rank, ranksConfig)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.meta_view.meta_view_helper.setRankItemData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemModel, rankIdx, ranksConfig)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- comp7.gui.impl.lobby.meta_view.meta_view_helper - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.Interval - **INHERITS** -> intervals.Interval (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.Interval - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.Interval._Interval__compare (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.State - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.State - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.State._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.Division - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.Division - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.Division._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.meta_view_helper - **IMPORTS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.ProgressionDivision - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.ProgressionDivision - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.ProgressionDivision.getState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.ProgressionDivision - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.ProgressionDivision.setName (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.ProgressionDivision - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.ProgressionDivision.getName (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.ProgressionDivision - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.ProgressionDivision._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.ProgressionDivision - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.ProgressionDivision.setState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.Rank - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_view_helper.Rank - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_view_helper.Rank._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_view_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.meta_view_helper - **IMPORTS** -> typing (Runtime module namespace reference)