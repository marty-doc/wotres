# comp7.gui.impl.lobby.comp7_helpers.comp7_shared

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.gui.impl.lobby.comp7_helpers.comp7_shared
- **Objects:** 119
- **Updated:** 2026-12-02 10:58:16

## Objects

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_shared.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "Division", 
    "IComp7Controller", 
    "REQ_CRITERIA", 
    "Rank", 
    "absolute_import", 
    "dependency", 
    "findFirst", 
    "getComp7Criteria", 
    "getDivisionEnumValue", 
    "getPlayerDivision", 
    "getPlayerDivisionByDvsnID", 
    "getPlayerDivisionByRankAndIndex", 
    "getPlayerDivisionByRating", 
    "getRankById", 
    "getRankByName", 
    "getRankEnumValue", 
    "getRankOrder", 
    "getRating", 
    "hasPlayerRankInactivityWarning", 
    "hasRankInactivity", 
    "isElite", 
    "isQualification", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.Division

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.Division._member_type_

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
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.Division"
}

**Additional Topics:** User Interface, Localization and Text

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller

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

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Platform and System Integration

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.Rank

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.Rank._member_type_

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
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_shared.Rank"
}

**Additional Topics:** User Interface, Localization and Text

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.getComp7Criteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.getDivisionEnumValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (division)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.getPlayerDivision

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.getPlayerDivisionByDvsnID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.getPlayerDivisionByRankAndIndex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.getPlayerDivisionByRating

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.getRankById

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rankId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.getRankByName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.getRankEnumValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (division)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.getRankOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.getRating

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.hasPlayerRankInactivityWarning

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.hasRankInactivity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.isElite

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_shared.isQualification

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface

## Relationships

- comp7.gui.impl.lobby.comp7_helpers.comp7_shared - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.Division - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.Division - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.Division._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.Rank - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.Rank - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.Rank._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.NONE (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.SHELL (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.SECRET (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.BADGE (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.ALL (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared.REQ_CRITERIA.BOOSTER (Runtime class dictionary)