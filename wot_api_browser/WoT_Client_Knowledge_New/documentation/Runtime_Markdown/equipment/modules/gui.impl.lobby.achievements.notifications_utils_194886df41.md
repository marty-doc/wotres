# gui.impl.lobby.achievements.notifications_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.achievements.notifications_utils
- **Objects:** 123
- **Updated:** 2026-12-02 11:10:27

## Objects

### gui.impl.lobby.achievements.notifications_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/achievements/notifications_utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "ABCMeta", 
    "AchievementsLayoutStates", 
    "FLAG_STATUS", 
    "IAchievements20Controller", 
    "IItemsCache", 
    "ILobbyContext", 
    "NotificationsRuleProcessor", 
    "WTRStageChecker", 
    "_NotificationAchievementEditingEnabled", 
    "_NotificationChangeRank", 
    "_NotificationNewMedal", 
    "_NotificationNewSummaryPage", 
    "_NotificationRatingEnabled", 
    "_NotificationRule", 
    "_logger", 
    "abstractmethod", 
    "buildRules", 
    "dependency", 
    "getNormalizedValue", 
    "getStagesOfWTR", 
    "isEditingEnabled", 
    "isLayoutEnabled", 
    "isSummaryEnabled", 
    "isWTREnabled", 
    "logging", 
    "weakref"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ABCMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_invalidation_counter", 
    "_dump_registry", 
    "register"
  ], 
  "bases": [
    "__builtin__.type"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ABCMeta._dump_registry

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ABCMeta"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ABCMeta.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subclass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ABCMeta"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.AchievementsLayoutStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AUTO", 
    "MANUAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.AchievementsLayoutStates._member_type_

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
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.AchievementsLayoutStates"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.FLAG_STATUS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "SET", 
    "UNSET", 
    "VISITED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "getAchievementEditingEnabledStatus", 
    "getAchievementsTabCounter", 
    "getFirstEntryStatus", 
    "getInitialBattleCount", 
    "getMaxWtrPoints", 
    "getMedalAddedStatus", 
    "getMedalCountInfo", 
    "getPrevAchievementsList", 
    "getRatingCalculatedStatus", 
    "getRatingChangedStatus", 
    "getWtrPrevPoints", 
    "getWtrPrevPointsNotification", 
    "getWtrPrevRank", 
    "getWtrPrevSubRank", 
    "onRankDecrease", 
    "onRankIncrease", 
    "onSummaryPageVisited", 
    "onUpdate", 
    "setAchievementEditingEnabledStatus", 
    "setFirstEntryStatus", 
    "setInitialBattleCount", 
    "setMaxWtrPoints", 
    "setMedalAddedStatus", 
    "setMedalCountInfo", 
    "setPrevAchievementsList", 
    "setRatingCalculatedStatus", 
    "setRatingChangedStatus", 
    "setWtrPrevPoints", 
    "setWtrPrevPointsNotification", 
    "setWtrPrevRank", 
    "setWtrPrevSubRank", 
    "showEditAvailable", 
    "showNewSummaryEnabled", 
    "showRankedComplete", 
    "showRatingChanged", 
    "showRatingUpgrade"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getAchievementEditingEnabledStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getAchievementsTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getFirstEntryStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getInitialBattleCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getMaxWtrPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getMedalAddedStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getMedalCountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getPrevAchievementsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getRatingCalculatedStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getRatingChangedStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getWtrPrevPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getWtrPrevPointsNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getWtrPrevRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getWtrPrevSubRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.onSummaryPageVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setAchievementEditingEnabledStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setFirstEntryStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setInitialBattleCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setMaxWtrPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setMedalAddedStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setMedalCountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setPrevAchievementsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setRatingCalculatedStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setRatingChangedStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setWtrPrevPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setWtrPrevPointsNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setWtrPrevRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setWtrPrevSubRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.showEditAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.showNewSummaryEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.showRankedComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.showRatingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.showRatingUpgrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Vehicles

### gui.impl.lobby.achievements.notifications_utils.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "fini", 
    "process", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor.process

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.WTRStageChecker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_flatStages", 
    "_stagesRatingsCache", 
    "getStage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.WTRStageChecker.getStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wtr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.WTRStageChecker"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "do", 
    "prereq", 
    "req"
  ], 
  "bases": [
    "gui.impl.lobby.achievements.notifications_utils._NotificationRule"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled.do

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled.prereq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled.req

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "do", 
    "prereq", 
    "req"
  ], 
  "bases": [
    "gui.impl.lobby.achievements.notifications_utils._NotificationRule"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank.do

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank.prereq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank.req

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "do", 
    "prereq", 
    "req"
  ], 
  "bases": [
    "gui.impl.lobby.achievements.notifications_utils._NotificationRule"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal.do

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal.prereq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal.req

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "do", 
    "prereq", 
    "req"
  ], 
  "bases": [
    "gui.impl.lobby.achievements.notifications_utils._NotificationRule"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage.do

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage.prereq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage.req

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "do", 
    "prereq", 
    "req"
  ], 
  "bases": [
    "gui.impl.lobby.achievements.notifications_utils._NotificationRule"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled.do

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled.prereq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled.req

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils._NotificationRule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_itemsCache", 
    "_lobbyContext", 
    "do", 
    "prereq", 
    "req"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils._NotificationRule.do

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationRule"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils._NotificationRule.prereq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationRule"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils._NotificationRule.req

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationRule"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.abstractmethod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (funcobj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.buildRules

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctrl)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.getNormalizedValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (targetValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.getStagesOfWTR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.isEditingEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.isLayoutEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.isSummaryEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.notifications_utils.isWTREnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

## Relationships

- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getMedalAddedStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getWtrPrevRank (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getAchievementsTabCounter (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.showRatingUpgrade (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setAchievementEditingEnabledStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setWtrPrevPoints (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getWtrPrevPoints (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setWtrPrevPointsNotification (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getRatingChangedStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getWtrPrevPointsNotification (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setWtrPrevSubRank (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getInitialBattleCount (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.showRatingChanged (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getWtrPrevSubRank (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.onSummaryPageVisited (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setMedalAddedStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getPrevAchievementsList (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getRatingCalculatedStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.showRankedComplete (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setRatingChangedStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setInitialBattleCount (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.showNewSummaryEnabled (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setPrevAchievementsList (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getMaxWtrPoints (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setMedalCountInfo (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setRatingCalculatedStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setFirstEntryStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getAchievementEditingEnabledStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.showEditAvailable (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getMedalCountInfo (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setMaxWtrPoints (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setWtrPrevRank (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getFirstEntryStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.AchievementsLayoutStates - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils.AchievementsLayoutStates - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.AchievementsLayoutStates._member_type_ (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled - **INHERITS** -> gui.impl.lobby.achievements.notifications_utils._NotificationRule (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled.do (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled.prereq (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled.req (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor.fini (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor.start (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor.process (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor.stop (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.WTRStageChecker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils.WTRStageChecker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.WTRStageChecker.getStage (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.notifications_utils.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.achievements.notifications_utils.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.notifications_utils.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.achievements.notifications_utils.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.notifications_utils.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.achievements.notifications_utils.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal - **INHERITS** -> gui.impl.lobby.achievements.notifications_utils._NotificationRule (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal.do (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal.prereq (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal.req (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.FLAG_STATUS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.achievements.notifications_utils._NotificationRule - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils._NotificationRule - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils._NotificationRule.do (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationRule - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils._NotificationRule.req (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationRule - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils._NotificationRule.prereq (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled - **INHERITS** -> gui.impl.lobby.achievements.notifications_utils._NotificationRule (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled.do (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled.prereq (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled.req (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ABCMeta - **INHERITS** -> __builtin__.type (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils.ABCMeta - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ABCMeta._dump_registry (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ABCMeta - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils.ABCMeta.register (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage - **INHERITS** -> gui.impl.lobby.achievements.notifications_utils._NotificationRule (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage.do (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage.prereq (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage.req (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank - **INHERITS** -> gui.impl.lobby.achievements.notifications_utils._NotificationRule (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank.do (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank.prereq (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank - **DECLARES_METHOD** -> gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank.req (Runtime class dictionary)