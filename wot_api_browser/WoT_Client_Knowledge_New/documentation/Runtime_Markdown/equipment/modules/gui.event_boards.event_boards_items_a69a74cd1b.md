# gui.event_boards.event_boards_items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.event_boards.event_boards_items
- **Objects:** 350
- **Updated:** 2026-12-02 11:05:02

## Objects

### gui.event_boards.event_boards_items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/event_boards/event_boards_items.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 65, 
  "attribute_names": [
    "BigWorld", 
    "CALCULATION_METHODS", 
    "CALCULATION_METHODS_TYPE", 
    "CONST_CONTAINER", 
    "EVENTS_ERROR_CODE", 
    "EVENTS_TYPES", 
    "EVENT_DATE_TYPE", 
    "EVENT_STATE", 
    "EVENT_TYPE", 
    "EventBoardsSettings", 
    "EventSettings", 
    "EventsList", 
    "EventsSettings", 
    "ExcelItem", 
    "GUI_ITEM_TYPE", 
    "GUI_NATIONS", 
    "HangarFlagData", 
    "IPlayerProgression", 
    "InfoItem", 
    "InfoMax", 
    "InfoSumAll", 
    "InfoSumM", 
    "InfoSumMSeqN", 
    "InfoSumSeqN", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "LeaderBoard", 
    "Limits", 
    "Method", 
    "MyEventsTop", 
    "MyInfoInLeaderBoard", 
    "OBJECTIVE_PARAMETERS", 
    "PLAYER_STATE_REASON", 
    "PlayerEventsData", 
    "PrimeTime", 
    "PrimeTimes", 
    "RES_ICONS", 
    "RewardByRank", 
    "RewardGroup", 
    "RewardGroups", 
    "RewardItem", 
    "RewardsByRank", 
    "SET_DATA_STATUS_CODE", 
    "TopItem", 
    "TopMetaItem", 
    "VEHICLE_TYPES_ORDER", 
    "WOODEN_RIBBON", 
    "_logger", 
    "defaultdict", 
    "event_boards_timer", 
    "findFirst", 
    "isDataSchemaValid", 
    "itertools", 
    "logging", 
    "mapTextureToTheMemory", 
    "parseIntCompactDescr", 
    "removeTextureFromMemory", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.CALCULATION_METHODS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLECOUNTSTAT3", 
    "MAX", 
    "SUMALL", 
    "SUMMSEQN", 
    "SUMN", 
    "SUMSEQN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.CONST_CONTAINER"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.CONST_CONTAINER"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.CONST_CONTAINER"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.CONST_CONTAINER"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.CONST_CONTAINER"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.CONST_CONTAINER"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.EVENTS_ERROR_CODE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "GET_DATA", 
    "JOIN", 
    "LEAVE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.EVENT_DATE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "END", 
    "PARTICIPANTS_FREEZE", 
    "PUBLISH", 
    "REWARDING", 
    "START"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.EVENT_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "CANCELED", 
    "JOINED", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.EVENT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CLASS", 
    "LEVEL", 
    "NATION", 
    "ROLE", 
    "TEAMS", 
    "VEHICLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.EventBoardsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "cleanEventsData", 
    "fini", 
    "getEventsSettings", 
    "getMyEventsTop", 
    "getPlayerEventsData", 
    "hasEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventBoardsSettings.cleanEventsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventBoardsSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventBoardsSettings.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventBoardsSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventBoardsSettings.getEventsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventBoardsSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventBoardsSettings.getMyEventsTop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventBoardsSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventBoardsSettings.getPlayerEventsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventBoardsSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventBoardsSettings.hasEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventBoardsSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 62, 
  "attribute_names": [
    "EVENT_DAYS_LEFT_TO_START", 
    "EVENT_FINISHED_DURATION", 
    "EVENT_STARTED_DURATION_PERCENTAGE", 
    "EVENT_TO_END_DATA_DURATION_PERCENTAGE", 
    "_CUSTOM_UI_BATTLE_TYPES", 
    "_EventSettings__getImage", 
    "_EventSettings__makeLeaderboards", 
    "_EventSettings__mapping", 
    "_EventSettings__onImageReceive", 
    "_EventSettings__prefetchImages", 
    "_EventSettings__requestImage", 
    "getAvailableServers", 
    "getBattleType", 
    "getCardinality", 
    "getDistance", 
    "getEndDate", 
    "getEndDateTs", 
    "getEventID", 
    "getFormattedRemainingTime", 
    "getImages", 
    "getIsSquadAllowed", 
    "getKeyArtBig", 
    "getKeyArtSmall", 
    "getLeaderboard", 
    "getLeaderboardID", 
    "getLeaderboardViewSize", 
    "getLeaderboards", 
    "getLimits", 
    "getManual", 
    "getMethod", 
    "getName", 
    "getObjectiveParameter", 
    "getPageSize", 
    "getParticipantsFreezeDeadline", 
    "getParticipantsFreezeDeadlineTs", 
    "getPrimeTimes", 
    "getPromoBonuses", 
    "getPublishDate", 
    "getRewardingDate", 
    "getRewardsByRank", 
    "getStartDate", 
    "getStartDateTs", 
    "getType", 
    "hasCustomUI", 
    "isActive", 
    "isAfterEnd", 
    "isAtBeginning", 
    "isAvailableServer", 
    "isEndSoon", 
    "isFinished", 
    "isRegistrationFinishSoon", 
    "isRegistrationFinished", 
    "isStartSoon", 
    "isStarted", 
    "removeImages", 
    "setData", 
    "setImages"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings._EventSettings__getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, default)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings._EventSettings__makeLeaderboards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings._EventSettings__onImageReceive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, img)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings._EventSettings__prefetchImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefetchKeyArtBig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings._EventSettings__requestImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.event_boards.event_boards_items.EventSettings.getAvailableServers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_items.EventSettings.getBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_items.EventSettings.getCardinality

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.getDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.getEndDateTs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.getEventID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.getFormattedRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dateType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.getIsSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.getKeyArtBig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.getKeyArtSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.getLeaderboard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leaderboardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.getLeaderboardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.getLeaderboardViewSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.getLeaderboards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.getManual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.getMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.getObjectiveParameter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.event_boards.event_boards_items.EventSettings.getPageSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.getParticipantsFreezeDeadline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.getParticipantsFreezeDeadlineTs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.getPrimeTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.getPromoBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.getPublishDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.getRewardingDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Resources and Configuration

### gui.event_boards.event_boards_items.EventSettings.getRewardsByRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Resources and Configuration

### gui.event_boards.event_boards_items.EventSettings.getStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.getStartDateTs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.hasCustomUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.isAfterEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.isAtBeginning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.isAvailableServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_items.EventSettings.isEndSoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.isRegistrationFinishSoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.isRegistrationFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.isStartSoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.removeImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventSettings.setImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, images, prefetchKeyArtBig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.EventsList

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "getCanJoin", 
    "getEventID", 
    "getPlayerState", 
    "getPlayerStateReasons", 
    "getPlayersInEvent", 
    "setData", 
    "updateStateReason"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.EventsList.getCanJoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventsList"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.EventsList.getEventID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventsList"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.EventsList.getPlayerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventsList"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.EventsList.getPlayerStateReasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventsList"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.EventsList.getPlayersInEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventsList"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.EventsList.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventsList"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.EventsList.updateStateReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.EventsList"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.ExcelItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_ExcelItem__setInfoData", 
    "getClanColor", 
    "getClanTag", 
    "getInfo", 
    "getName", 
    "getP1", 
    "getP2", 
    "getP3", 
    "getRank", 
    "getSpaId", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.ExcelItem._ExcelItem__setInfoData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, methodType, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.ExcelItem"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.ExcelItem.getClanColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.ExcelItem"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.ExcelItem.getClanTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.ExcelItem"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.ExcelItem.getInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.ExcelItem"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.ExcelItem.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.ExcelItem"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.ExcelItem.getP1

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.ExcelItem"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.ExcelItem.getP2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.ExcelItem"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.ExcelItem.getP3

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.ExcelItem"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.ExcelItem.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.ExcelItem"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.ExcelItem.getSpaId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.ExcelItem"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.ExcelItem.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, methodType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.ExcelItem"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.IPlayerProgression

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_isDataStructureValid", 
    "fromRawData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_items.IPlayerProgression._isDataStructureValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.IPlayerProgression"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_items.IPlayerProgression.fromRawData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rawData, eventID, leaderboardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.IPlayerProgression"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_items.InfoItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getMethodType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoItem.getMethodType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoItem"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoMax

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "getAssistedDamage", 
    "getBattleResult", 
    "getBattleTs", 
    "getBlockedDamage", 
    "getDamage", 
    "getExp", 
    "getFrags", 
    "getIsInSquad", 
    "getVehicleCd"
  ], 
  "bases": [
    "gui.event_boards.event_boards_items.InfoItem"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoMax.getAssistedDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoMax"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoMax.getBattleResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoMax"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoMax.getBattleTs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoMax"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoMax.getBlockedDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoMax"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoMax.getDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoMax"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoMax.getExp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoMax"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoMax.getFrags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoMax"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoMax.getIsInSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoMax"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoMax.getVehicleCd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoMax"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_items.InfoSumAll

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getAvgAssistedDamage", 
    "getAvgDamageDealt", 
    "getExp", 
    "getWinRate"
  ], 
  "bases": [
    "gui.event_boards.event_boards_items.InfoItem"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumAll.getAvgAssistedDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumAll"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumAll.getAvgDamageDealt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumAll"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumAll.getExp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumAll"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumAll.getWinRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumAll"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumM

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getAssistedDamage", 
    "getBattleResult", 
    "getBattleTs", 
    "getDamage", 
    "getExp", 
    "getFrags", 
    "getIsInSquad", 
    "getVehicleCd"
  ], 
  "bases": [
    "gui.event_boards.event_boards_items.InfoItem"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumM.getAssistedDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumM"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumM.getBattleResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumM"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumM.getBattleTs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumM"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumM.getDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumM"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumM.getExp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumM"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumM.getFrags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumM"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumM.getIsInSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumM"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumM.getVehicleCd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumM"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_items.InfoSumMSeqN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "getAssistedDamage", 
    "getBattleResult", 
    "getBattleTs", 
    "getDamage", 
    "getExp", 
    "getFrags", 
    "getIsInSquad", 
    "getUsedInCalculations", 
    "getVehicleCd"
  ], 
  "bases": [
    "gui.event_boards.event_boards_items.InfoItem"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumMSeqN.getBattleResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumMSeqN"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumMSeqN.getBattleTs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumMSeqN"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumMSeqN.getDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumMSeqN"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumMSeqN.getFrags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumMSeqN"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumMSeqN.getIsInSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumMSeqN"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumMSeqN.getUsedInCalculations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumMSeqN"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumMSeqN.getVehicleCd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumMSeqN"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_items.InfoSumSeqN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getAssistedDamage", 
    "getBattleResult", 
    "getBattleTs", 
    "getDamage", 
    "getExp", 
    "getFrags", 
    "getIsInSquad", 
    "getVehicleCd"
  ], 
  "bases": [
    "gui.event_boards.event_boards_items.InfoItem"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumSeqN.getAssistedDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumSeqN"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumSeqN.getBattleResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumSeqN"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumSeqN.getBattleTs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumSeqN"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumSeqN.getDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumSeqN"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumSeqN.getExp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumSeqN"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumSeqN.getFrags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumSeqN"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumSeqN.getIsInSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumSeqN"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.InfoSumSeqN.getVehicleCd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumSeqN"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_items.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Logging and Diagnostics

### gui.event_boards.event_boards_items.Limits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_Limits__doesVehicleExist", 
    "getBattlesCountMin", 
    "getIsRegistrationNeeded", 
    "getNations", 
    "getRegistrationDateMax", 
    "getRegistrationDateMaxTs", 
    "getVehicles", 
    "getVehiclesClasses", 
    "getVehiclesLevels", 
    "getVehiclesWhiteList", 
    "getWinRateMax", 
    "getWinRateMin", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.Limits._Limits__doesVehicleExist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.Limits"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_items.Limits.getBattlesCountMin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.Limits"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.Limits.getIsRegistrationNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.Limits"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.Limits.getNations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.Limits"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.Limits.getRegistrationDateMax

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.Limits"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.Limits.getRegistrationDateMaxTs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.Limits"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.Limits.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leaderboardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.Limits"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_items.Limits.getVehiclesClasses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.Limits"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_items.Limits.getVehiclesLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.Limits"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_items.Limits.getVehiclesWhiteList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.Limits"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_items.Limits.getWinRateMax

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.Limits"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.Limits.getWinRateMin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.Limits"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.Limits.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.Limits"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.Method

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getCardinality", 
    "getDistance", 
    "getName", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.Method.getCardinality

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.Method"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.Method.getDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.Method"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.Method.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.Method"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.Method.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.Method"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.MyEventsTop

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "EXPECTED_FIELDS", 
    "EXPECTED_FIELDS_DATA", 
    "EXPECTED_FIELDS_ITEM_DATA", 
    "EXPECTED_FIELDS_ITEM_META", 
    "_MyEventsTop__isDataStructureValid", 
    "cleanData", 
    "getMyEventTop", 
    "getMyEventsTopList", 
    "getMyEventsTopMeta", 
    "getMyLeaderboardEventTop", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.MyEventsTop._MyEventsTop__isDataStructureValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.MyEventsTop"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.MyEventsTop.cleanData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.MyEventsTop"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.MyEventsTop.getMyEventTop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.MyEventsTop"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.MyEventsTop.getMyEventsTopList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.MyEventsTop"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.MyEventsTop.getMyEventsTopMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.MyEventsTop"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.MyEventsTop.getMyLeaderboardEventTop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventId, leadeboardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.MyEventsTop"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.MyEventsTop.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.MyEventsTop"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "EXPECTED_FIELDS", 
    "_MyInfoInLeaderBoard__isDataStructureValid", 
    "getBattlesCount", 
    "getClanColor", 
    "getClanTag", 
    "getEventID", 
    "getIsInsideViewsize", 
    "getLastInLeaderboardValue", 
    "getLeaderboardID", 
    "getP1", 
    "getP2", 
    "getP3", 
    "getPageNumber", 
    "getRank", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard._MyInfoInLeaderBoard__isDataStructureValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getClanColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getClanTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getEventID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getIsInsideViewsize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard"
}

**Additional Topics:** User Interface, Events and Handlers

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getLastInLeaderboardValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getLeaderboardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getP1

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getP2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getP3

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getPageNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData, eventID, leaderboardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.OBJECTIVE_PARAMETERS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DAMAGEASSISTED", 
    "DAMAGEDEALT", 
    "ORIGINALXP", 
    "WINS", 
    "XP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.event_boards.event_boards_items.PLAYER_STATE_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BYAGE", 
    "BYBAN", 
    "BYBATTLESCOUNT", 
    "BYWINRATE", 
    "SPECIALACCOUNT", 
    "VEHICLESMISSING", 
    "WASUNREGISTERED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.PlayerEventsData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "EXPECTED_FIELDS", 
    "EXPECTED_FIELDS_EVENTS_LIST", 
    "_PlayerEventsData__isDataStructureValid", 
    "cleanData", 
    "clearData", 
    "getBattlesCount", 
    "getEventsList", 
    "getPlayerStateByEventId", 
    "getWinRate", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.PlayerEventsData._PlayerEventsData__isDataStructureValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.PlayerEventsData"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.PlayerEventsData.cleanData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.PlayerEventsData"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.PlayerEventsData.clearData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.PlayerEventsData"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.PlayerEventsData.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.PlayerEventsData"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.PlayerEventsData.getEventsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.PlayerEventsData"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.PlayerEventsData.getPlayerStateByEventId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.PlayerEventsData"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.PlayerEventsData.getWinRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.PlayerEventsData"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.PlayerEventsData.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.PlayerEventsData"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.PrimeTime

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "getEndLocalTime", 
    "getEndTime", 
    "getServer", 
    "getStartLocalTime", 
    "getStartTime", 
    "isActive", 
    "setData", 
    "timeToActive"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.PrimeTime.getEndLocalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.PrimeTime"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.PrimeTime.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.PrimeTime"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.PrimeTime.getServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.PrimeTime"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.PrimeTime.getStartLocalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.PrimeTime"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.PrimeTime.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.PrimeTime"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.PrimeTime.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.PrimeTime"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.PrimeTime.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.PrimeTime"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.PrimeTime.timeToActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.PrimeTime"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.PrimeTimes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getPrimeTimes", 
    "isEmpty", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.PrimeTimes.getPrimeTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.PrimeTimes"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.PrimeTimes.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.PrimeTimes"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.PrimeTimes.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.PrimeTimes"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.event_boards.event_boards_items.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.event_boards.event_boards_items.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.event_boards.event_boards_items.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, User Interface, Hangar and Garage

### gui.event_boards.event_boards_items.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_items.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_items.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_items.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_items.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_items.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_items.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, File System and Packages, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, File System and Packages, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_items.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.event_boards.event_boards_items.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.event_boards.event_boards_items.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.event_boards.event_boards_items.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_items.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_items.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_items.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_items.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_items.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** User Interface, Events and Handlers, File System and Packages, Vehicles

### gui.event_boards.event_boards_items.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.event_boards.event_boards_items.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.event_boards.event_boards_items.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_items.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_items.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_items.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.event_boards.event_boards_items.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_items.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_items.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_items.RewardByRank

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getCategoryMinMax", 
    "getLeaderboardID", 
    "getRewardCategoryNumber", 
    "getRewardGroups", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_items.RewardByRank.getCategoryMinMax

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RewardByRank"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_items.RewardByRank.getLeaderboardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RewardByRank"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_items.RewardByRank.getRewardCategoryNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, myPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RewardByRank"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_items.RewardByRank.getRewardGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RewardByRank"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_items.RewardByRank.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RewardByRank"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_items.RewardGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getRewardType", 
    "getRewardsAmount", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_items.RewardGroup.getRewardType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RewardGroup"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_items.RewardGroup.getRewardsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RewardGroup"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_items.RewardGroup.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RewardGroup"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_items.RewardGroups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getRankMinMax", 
    "getRewardCategoryNumber", 
    "getRewards", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_items.RewardGroups.getRankMinMax

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RewardGroups"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_items.RewardGroups.getRewardCategoryNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RewardGroups"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_items.RewardGroups.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RewardGroups"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_items.RewardGroups.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RewardGroups"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_items.RewardItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getPageNumber", 
    "getRewardCategoryNumber", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_items.RewardItem.getPageNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RewardItem"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_items.RewardItem.getRewardCategoryNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RewardItem"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_items.RewardItem.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, pageNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RewardItem"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_items.RewardsByRank

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getRewardByRank", 
    "getRewardsByRank", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_items.RewardsByRank.getRewardByRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leaderboardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RewardsByRank"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_items.RewardsByRank.getRewardsByRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RewardsByRank"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_items.RewardsByRank.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.RewardsByRank"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_items.TopItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "getBattlesCount", 
    "getEventID", 
    "getLastInLeaderboardValue", 
    "getLeaderboardID", 
    "getMyPosition", 
    "getMyValue", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.TopItem.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.TopItem"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.TopItem.getEventID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.TopItem"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.TopItem.getLastInLeaderboardValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.TopItem"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.TopItem.getLeaderboardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.TopItem"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.TopItem.getMyPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.TopItem"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.TopItem.getMyValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.TopItem"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.TopItem.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.TopItem"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.TopMetaItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getLastLeaderboardRecalculationTS", 
    "getNextLeaderboardRecalculationTS", 
    "getRecalculationInterval", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.TopMetaItem.getLastLeaderboardRecalculationTS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.TopMetaItem"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.TopMetaItem.getNextLeaderboardRecalculationTS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.TopMetaItem"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.TopMetaItem.getRecalculationInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.TopMetaItem"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.TopMetaItem.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.TopMetaItem"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.WOODEN_RIBBON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items._logger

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

**Additional Topics:** Events and Handlers, User Interface, Logging and Diagnostics

### gui.event_boards.event_boards_items.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.event_boards.event_boards_items.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_items.defaultdict"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.isDataSchemaValid

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (expectedFields, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.event_boards_items.mapTextureToTheMemory

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Graphics and Rendering

### gui.event_boards.event_boards_items.parseIntCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- gui.event_boards.event_boards_items - **IMPORTS** -> gui.event_boards.event_boards_timer (Runtime module namespace reference)
- gui.event_boards.event_boards_items.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getResource (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.PLAYER_STATE_REASON - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.event_boards.event_boards_items.TopMetaItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.TopMetaItem - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.TopMetaItem.getRecalculationInterval (Runtime class dictionary)
- gui.event_boards.event_boards_items.TopMetaItem - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.TopMetaItem.getLastLeaderboardRecalculationTS (Runtime class dictionary)
- gui.event_boards.event_boards_items.TopMetaItem - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.TopMetaItem.getNextLeaderboardRecalculationTS (Runtime class dictionary)
- gui.event_boards.event_boards_items.TopMetaItem - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.TopMetaItem.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.event_boards.event_boards_items.RewardGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.RewardGroup - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RewardGroup.getRewardType (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardGroup - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RewardGroup.getRewardsAmount (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardGroup - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RewardGroup.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.PlayerEventsData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.PlayerEventsData - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.PlayerEventsData.clearData (Runtime class dictionary)
- gui.event_boards.event_boards_items.PlayerEventsData - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.PlayerEventsData._PlayerEventsData__isDataStructureValid (Runtime class dictionary)
- gui.event_boards.event_boards_items.PlayerEventsData - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.PlayerEventsData.cleanData (Runtime class dictionary)
- gui.event_boards.event_boards_items.PlayerEventsData - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.PlayerEventsData.getPlayerStateByEventId (Runtime class dictionary)
- gui.event_boards.event_boards_items.PlayerEventsData - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.PlayerEventsData.getEventsList (Runtime class dictionary)
- gui.event_boards.event_boards_items.PlayerEventsData - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.PlayerEventsData.getWinRate (Runtime class dictionary)
- gui.event_boards.event_boards_items.PlayerEventsData - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.PlayerEventsData.getBattlesCount (Runtime class dictionary)
- gui.event_boards.event_boards_items.PlayerEventsData - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.PlayerEventsData.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.InfoItem - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoItem.getMethodType (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoMax - **INHERITS** -> gui.event_boards.event_boards_items.InfoItem (Runtime class __bases__)
- gui.event_boards.event_boards_items.InfoMax - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoMax.getFrags (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoMax - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoMax.getBattleResult (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoMax - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoMax.getVehicleCd (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoMax - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoMax.getBattleTs (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoMax - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoMax.getBlockedDamage (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoMax - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoMax.getDamage (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoMax - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoMax.getIsInSquad (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoMax - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoMax.getAssistedDamage (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoMax - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoMax.getExp (Runtime class dictionary)
- gui.event_boards.event_boards_items.Method - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.Method - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.Method.getCardinality (Runtime class dictionary)
- gui.event_boards.event_boards_items.Method - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.Method.getDistance (Runtime class dictionary)
- gui.event_boards.event_boards_items.Method - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.Method.getName (Runtime class dictionary)
- gui.event_boards.event_boards_items.Method - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.Method.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumAll - **INHERITS** -> gui.event_boards.event_boards_items.InfoItem (Runtime class __bases__)
- gui.event_boards.event_boards_items.InfoSumAll - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumAll.getAvgDamageDealt (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumAll - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumAll.getAvgAssistedDamage (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumAll - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumAll.getWinRate (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumAll - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumAll.getExp (Runtime class dictionary)
- gui.event_boards.event_boards_items.EVENT_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.event_boards.event_boards_items.RewardGroups - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.RewardGroups - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RewardGroups.getRewards (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardGroups - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RewardGroups.getRankMinMax (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardGroups - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RewardGroups.getRewardCategoryNumber (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardGroups - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RewardGroups.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getPromoBonuses (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getPublishDate (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getRewardsByRank (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getLeaderboardID (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getIsSquadAllowed (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings._EventSettings__prefetchImages (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getEndDateTs (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.isStarted (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.isRegistrationFinishSoon (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings._EventSettings__onImageReceive (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getLeaderboardViewSize (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getImages (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getStartDateTs (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getEndDate (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getLimits (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getEventID (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getName (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getMethod (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.isAvailableServer (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getKeyArtSmall (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getDistance (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getObjectiveParameter (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.isAtBeginning (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getFormattedRemainingTime (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getBattleType (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getPageSize (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.isRegistrationFinished (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getKeyArtBig (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.isFinished (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getType (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings._EventSettings__makeLeaderboards (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getLeaderboard (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getCardinality (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getManual (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getRewardingDate (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.isActive (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.hasCustomUI (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings._EventSettings__getImage (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getAvailableServers (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.isEndSoon (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.isAfterEnd (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getStartDate (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.setImages (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getParticipantsFreezeDeadlineTs (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings._EventSettings__requestImage (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.isStartSoon (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getPrimeTimes (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getParticipantsFreezeDeadline (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.removeImages (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventSettings.getLeaderboards (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardByRank - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.RewardByRank - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RewardByRank.getCategoryMinMax (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardByRank - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RewardByRank.getRewardGroups (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardByRank - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RewardByRank.getLeaderboardID (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardByRank - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RewardByRank.getRewardCategoryNumber (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardByRank - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RewardByRank.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.CALCULATION_METHODS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.event_boards.event_boards_items - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.event_boards.event_boards_items.InfoSumSeqN - **INHERITS** -> gui.event_boards.event_boards_items.InfoItem (Runtime class __bases__)
- gui.event_boards.event_boards_items.InfoSumSeqN - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumSeqN.getFrags (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumSeqN - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumSeqN.getBattleResult (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumSeqN - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumSeqN.getVehicleCd (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumSeqN - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumSeqN.getBattleTs (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumSeqN - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumSeqN.getDamage (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumSeqN - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumSeqN.getIsInSquad (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumSeqN - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumSeqN.getAssistedDamage (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumSeqN - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumSeqN.getExp (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventBoardsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.EventBoardsSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventBoardsSettings.cleanEventsData (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventBoardsSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventBoardsSettings.getEventsSettings (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventBoardsSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventBoardsSettings.hasEvents (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventBoardsSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventBoardsSettings.fini (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventBoardsSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventBoardsSettings.getPlayerEventsData (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventBoardsSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventBoardsSettings.getMyEventsTop (Runtime class dictionary)
- gui.event_boards.event_boards_items.EVENT_DATE_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.event_boards.event_boards_items.OBJECTIVE_PARAMETERS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.event_boards.event_boards_items - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.event_boards.event_boards_items.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.event_boards.event_boards_items.defaultdict - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.defaultdict.copy (Runtime class dictionary)
- gui.event_boards.event_boards_items.TopItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.TopItem - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.TopItem.getLastInLeaderboardValue (Runtime class dictionary)
- gui.event_boards.event_boards_items.TopItem - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.TopItem.getEventID (Runtime class dictionary)
- gui.event_boards.event_boards_items.TopItem - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.TopItem.getLeaderboardID (Runtime class dictionary)
- gui.event_boards.event_boards_items.TopItem - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.TopItem.getMyPosition (Runtime class dictionary)
- gui.event_boards.event_boards_items.TopItem - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.TopItem.getMyValue (Runtime class dictionary)
- gui.event_boards.event_boards_items.TopItem - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.TopItem.getBattlesCount (Runtime class dictionary)
- gui.event_boards.event_boards_items.TopItem - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.TopItem.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.Limits - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.Limits - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.Limits.getRegistrationDateMax (Runtime class dictionary)
- gui.event_boards.event_boards_items.Limits - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.Limits._Limits__doesVehicleExist (Runtime class dictionary)
- gui.event_boards.event_boards_items.Limits - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.Limits.getWinRateMax (Runtime class dictionary)
- gui.event_boards.event_boards_items.Limits - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.Limits.getWinRateMin (Runtime class dictionary)
- gui.event_boards.event_boards_items.Limits - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.Limits.getIsRegistrationNeeded (Runtime class dictionary)
- gui.event_boards.event_boards_items.Limits - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.Limits.getVehicles (Runtime class dictionary)
- gui.event_boards.event_boards_items.Limits - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.Limits.getNations (Runtime class dictionary)
- gui.event_boards.event_boards_items.Limits - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.Limits.getVehiclesLevels (Runtime class dictionary)
- gui.event_boards.event_boards_items.Limits - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.Limits.getVehiclesWhiteList (Runtime class dictionary)
- gui.event_boards.event_boards_items.Limits - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.Limits.getBattlesCountMin (Runtime class dictionary)
- gui.event_boards.event_boards_items.Limits - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.Limits.getRegistrationDateMaxTs (Runtime class dictionary)
- gui.event_boards.event_boards_items.Limits - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.Limits.getVehiclesClasses (Runtime class dictionary)
- gui.event_boards.event_boards_items.Limits - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.Limits.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.PrimeTimes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.PrimeTimes - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.PrimeTimes.isEmpty (Runtime class dictionary)
- gui.event_boards.event_boards_items.PrimeTimes - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.PrimeTimes.getPrimeTimes (Runtime class dictionary)
- gui.event_boards.event_boards_items.PrimeTimes - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.PrimeTimes.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.event_boards.event_boards_items.IPlayerProgression - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.IPlayerProgression - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.IPlayerProgression._isDataStructureValid (Runtime class dictionary)
- gui.event_boards.event_boards_items.IPlayerProgression - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.IPlayerProgression.fromRawData (Runtime class dictionary)
- gui.event_boards.event_boards_items.ExcelItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.ExcelItem - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.ExcelItem.getP1 (Runtime class dictionary)
- gui.event_boards.event_boards_items.ExcelItem - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.ExcelItem.getP3 (Runtime class dictionary)
- gui.event_boards.event_boards_items.ExcelItem - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.ExcelItem.getP2 (Runtime class dictionary)
- gui.event_boards.event_boards_items.ExcelItem - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.ExcelItem.getInfo (Runtime class dictionary)
- gui.event_boards.event_boards_items.ExcelItem - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.ExcelItem.getName (Runtime class dictionary)
- gui.event_boards.event_boards_items.ExcelItem - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.ExcelItem.getClanTag (Runtime class dictionary)
- gui.event_boards.event_boards_items.ExcelItem - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.ExcelItem.getRank (Runtime class dictionary)
- gui.event_boards.event_boards_items.ExcelItem - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.ExcelItem._ExcelItem__setInfoData (Runtime class dictionary)
- gui.event_boards.event_boards_items.ExcelItem - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.ExcelItem.getClanColor (Runtime class dictionary)
- gui.event_boards.event_boards_items.ExcelItem - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.ExcelItem.getSpaId (Runtime class dictionary)
- gui.event_boards.event_boards_items.ExcelItem - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.ExcelItem.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.EVENTS_ERROR_CODE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.event_boards.event_boards_items.EVENT_STATE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getIsInsideViewsize (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getLastInLeaderboardValue (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getLeaderboardID (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getP3 (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getBattlesCount (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.MyInfoInLeaderBoard._MyInfoInLeaderBoard__isDataStructureValid (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getP1 (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getClanTag (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getP2 (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getEventID (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getRank (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getClanColor (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getPageNumber (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.MyInfoInLeaderBoard.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumM - **INHERITS** -> gui.event_boards.event_boards_items.InfoItem (Runtime class __bases__)
- gui.event_boards.event_boards_items.InfoSumM - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumM.getFrags (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumM - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumM.getBattleResult (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumM - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumM.getVehicleCd (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumM - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumM.getBattleTs (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumM - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumM.getDamage (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumM - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumM.getIsInSquad (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumM - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumM.getAssistedDamage (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumM - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumM.getExp (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyEventsTop - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.MyEventsTop - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.MyEventsTop.getMyEventsTopList (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyEventsTop - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.MyEventsTop.cleanData (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyEventsTop - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.MyEventsTop.getMyEventTop (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyEventsTop - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.MyEventsTop.getMyLeaderboardEventTop (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyEventsTop - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.MyEventsTop.getMyEventsTopMeta (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyEventsTop - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.MyEventsTop.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyEventsTop - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.MyEventsTop._MyEventsTop__isDataStructureValid (Runtime class dictionary)
- gui.event_boards.event_boards_items.PrimeTime - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.PrimeTime - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.PrimeTime.getStartLocalTime (Runtime class dictionary)
- gui.event_boards.event_boards_items.PrimeTime - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.PrimeTime.getEndTime (Runtime class dictionary)
- gui.event_boards.event_boards_items.PrimeTime - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.PrimeTime.getEndLocalTime (Runtime class dictionary)
- gui.event_boards.event_boards_items.PrimeTime - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.PrimeTime.timeToActive (Runtime class dictionary)
- gui.event_boards.event_boards_items.PrimeTime - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.PrimeTime.getStartTime (Runtime class dictionary)
- gui.event_boards.event_boards_items.PrimeTime - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.PrimeTime.getServer (Runtime class dictionary)
- gui.event_boards.event_boards_items.PrimeTime - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.PrimeTime.isActive (Runtime class dictionary)
- gui.event_boards.event_boards_items.PrimeTime - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.PrimeTime.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.event_boards.event_boards_items.EventsList - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.EventsList - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventsList.getPlayersInEvent (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsList - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventsList.getEventID (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsList - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventsList.getPlayerStateReasons (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsList - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventsList.updateStateReason (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsList - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventsList.getCanJoin (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsList - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventsList.getPlayerState (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsList - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventsList.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.CONST_CONTAINER - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.event_boards.event_boards_items.CONST_CONTAINER - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.event_boards.event_boards_items.CONST_CONTAINER - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.event_boards.event_boards_items.CONST_CONTAINER - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.event_boards.event_boards_items.CONST_CONTAINER - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.event_boards.event_boards_items.CONST_CONTAINER - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.event_boards.event_boards_items.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.event_boards.event_boards_items.RewardItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.RewardItem - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RewardItem.getPageNumber (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardItem - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RewardItem.getRewardCategoryNumber (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardItem - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RewardItem.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardsByRank - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.RewardsByRank - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RewardsByRank.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardsByRank - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RewardsByRank.getRewardsByRank (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardsByRank - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.RewardsByRank.getRewardByRank (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumMSeqN - **INHERITS** -> gui.event_boards.event_boards_items.InfoItem (Runtime class __bases__)
- gui.event_boards.event_boards_items.InfoSumMSeqN - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumMSeqN.getFrags (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumMSeqN - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumMSeqN.getBattleResult (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumMSeqN - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumMSeqN.getVehicleCd (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumMSeqN - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumMSeqN.getBattleTs (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumMSeqN - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumMSeqN.getUsedInCalculations (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumMSeqN - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumMSeqN.getDamage (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumMSeqN - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumMSeqN.getIsInSquad (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumMSeqN - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumMSeqN.getAssistedDamage (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumMSeqN - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.InfoSumMSeqN.getExp (Runtime class dictionary)
- gui.event_boards.event_boards_items - **IMPORTS** -> itertools (Runtime module namespace reference)
- gui.event_boards.event_boards_items.HangarFlagData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.HangarFlagData - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.HangarFlagData._HangarFlagData__isDataStructureValid (Runtime class dictionary)
- gui.event_boards.event_boards_items.HangarFlagData - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.HangarFlagData.cleanEventsData (Runtime class dictionary)
- gui.event_boards.event_boards_items.HangarFlagData - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.HangarFlagData.wasCanceled (Runtime class dictionary)
- gui.event_boards.event_boards_items.HangarFlagData - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.HangarFlagData.isSpecialAccount (Runtime class dictionary)
- gui.event_boards.event_boards_items.HangarFlagData - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.HangarFlagData.canJoin (Runtime class dictionary)
- gui.event_boards.event_boards_items.HangarFlagData - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.HangarFlagData.getHangarFlags (Runtime class dictionary)
- gui.event_boards.event_boards_items.HangarFlagData - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.HangarFlagData.isRegistered (Runtime class dictionary)
- gui.event_boards.event_boards_items.HangarFlagData - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.HangarFlagData.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.SET_DATA_STATUS_CODE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.event_boards.event_boards_items.EventsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.EventsSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventsSettings.hasAnotherActiveEvents (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventsSettings.fini (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventsSettings.hasActiveEvents (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventsSettings._EventsSettings__isDataStructureValid (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventsSettings.getEvent (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventsSettings.hasActiveEventsByState (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventsSettings.getEventForVehicle (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventsSettings.cleanData (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventsSettings.getEvents (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.EventsSettings.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.LeaderBoard - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.LeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.LeaderBoard.getLeaderboardID (Runtime class dictionary)
- gui.event_boards.event_boards_items.LeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.LeaderBoard._LeaderBoard__isDataStructureValid (Runtime class dictionary)
- gui.event_boards.event_boards_items.LeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.LeaderBoard.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.LeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.LeaderBoard.getLastLeaderboardRecalculationTS (Runtime class dictionary)
- gui.event_boards.event_boards_items.LeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.LeaderBoard.getExcelItems (Runtime class dictionary)
- gui.event_boards.event_boards_items.LeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.LeaderBoard.getRecalculationInterval (Runtime class dictionary)
- gui.event_boards.event_boards_items.LeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.LeaderBoard.getRewards (Runtime class dictionary)
- gui.event_boards.event_boards_items.LeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.LeaderBoard.getLeaderboardType (Runtime class dictionary)
- gui.event_boards.event_boards_items.LeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.LeaderBoard.getNextLeaderboardRecalculationTS (Runtime class dictionary)
- gui.event_boards.event_boards_items.LeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.LeaderBoard.getPagesAmount (Runtime class dictionary)
- gui.event_boards.event_boards_items.LeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_items.LeaderBoard.getPageNumber (Runtime class dictionary)