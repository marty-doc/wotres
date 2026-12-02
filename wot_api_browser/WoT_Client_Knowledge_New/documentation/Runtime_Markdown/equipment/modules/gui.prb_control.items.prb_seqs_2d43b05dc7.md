# gui.prb_control.items.prb_seqs

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.items.prb_seqs
- **Objects:** 30
- **Updated:** 2026-12-02 11:15:46

## Objects

### gui.prb_control.items.prb_seqs

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/items/prb_seqs.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "AutoInviteItem", 
    "AutoInvitesIterator", 
    "BadgesHelper", 
    "PREBATTLE_CACHE_KEY", 
    "PREBATTLE_TYPE", 
    "PlayerPrbInfo", 
    "PrbListItem", 
    "PrbListIterator", 
    "RosterIterator", 
    "getPrebattleAutoInvites", 
    "makeLocalServerTime", 
    "passCensor", 
    "time"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_seqs.AutoInviteItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "addInfo", 
    "arenaTypeID", 
    "description", 
    "isValid", 
    "peripheryID", 
    "prbID", 
    "prbType", 
    "startTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.items.prb_seqs.AutoInvitesIterator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.items.prb_seqs.BadgesHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_BadgesHelper__getBadgeExtraInfo", 
    "_BadgesHelper__getBadgeID", 
    "_BadgesHelper__getSelectedBadges", 
    "getBadge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_seqs.BadgesHelper._BadgesHelper__getBadgeExtraInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_seqs.BadgesHelper"
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_seqs.BadgesHelper._BadgesHelper__getBadgeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_seqs.BadgesHelper"
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_seqs.BadgesHelper._BadgesHelper__getSelectedBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_seqs.BadgesHelper"
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_seqs.BadgesHelper.getBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_seqs.BadgesHelper"
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_seqs.PREBATTLE_CACHE_KEY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ARENA_TYPE_ID", 
    "CLUSTER_ID", 
    "COMMENT", 
    "CREATE_TIME", 
    "CREATOR", 
    "CREATOR_BADGES", 
    "CREATOR_CLAN_ABBREV", 
    "CREATOR_CLAN_DB_ID", 
    "CREATOR_DB_ID", 
    "CREATOR_IGR_TYPE", 
    "DESCRIPTION", 
    "IS_FULL", 
    "IS_OPENED", 
    "PLAYER_COUNT", 
    "ROUND_LENGTH", 
    "START_TIME", 
    "STATE", 
    "TYPE"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.prb_seqs.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.prb_seqs.PlayerPrbInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "accID", 
    "badges", 
    "clanAbbrev", 
    "clanDBID", 
    "dbID", 
    "getBadge", 
    "getEnhancementModules", 
    "getEnhancementVisibility", 
    "getFullName", 
    "getVehicle", 
    "group", 
    "igrType", 
    "inBattle", 
    "isCreator", 
    "isCurrentPlayer", 
    "isOffline", 
    "isReady", 
    "isVehicleSpecified", 
    "lobbyContext", 
    "name", 
    "regionCode", 
    "role", 
    "roster", 
    "state", 
    "time", 
    "vehCompDescr", 
    "vehEnhancements"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_seqs.PlayerPrbInfo.getBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_seqs.PlayerPrbInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_seqs.PlayerPrbInfo.getEnhancementModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_seqs.PlayerPrbInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_seqs.PlayerPrbInfo.getEnhancementVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_seqs.PlayerPrbInfo"
}

**Additional Topics:** Detection and Visibility, User Interface

### gui.prb_control.items.prb_seqs.PlayerPrbInfo.getFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_seqs.PlayerPrbInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_seqs.PlayerPrbInfo.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_seqs.PlayerPrbInfo"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_seqs.PlayerPrbInfo.inBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_seqs.PlayerPrbInfo"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.prb_seqs.PlayerPrbInfo.isCurrentPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_seqs.PlayerPrbInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_seqs.PlayerPrbInfo.isOffline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_seqs.PlayerPrbInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_seqs.PlayerPrbInfo.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_seqs.PlayerPrbInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_seqs.PlayerPrbInfo.isVehicleSpecified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_seqs.PlayerPrbInfo"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.prb_seqs.PrbListItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "arenaTypeID", 
    "badges", 
    "clanAbbrev", 
    "comment", 
    "creator", 
    "creatorDbId", 
    "creatorIgrType", 
    "getBadge", 
    "getCensoredComment", 
    "getCreatorFullName", 
    "isOpened", 
    "playersCount", 
    "prbClusterID", 
    "prbID", 
    "time"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_seqs.PrbListItem.getBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_seqs.PrbListItem"
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_seqs.PrbListItem.getCensoredComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_seqs.PrbListItem"
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_seqs.PrbListItem.getCreatorFullName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.prb_seqs.PrbListItem"
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_seqs.PrbListIterator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prebattles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.items.prb_seqs.RosterIterator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (roster_data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.items.prb_seqs.getPrebattleAutoInvites

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication

### gui.prb_control.items.prb_seqs.makeLocalServerTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (serverTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.prb_control.items.prb_seqs.passCensor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.prb_control.items.prb_seqs.PrbListItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.prb_seqs.PrbListItem - **DECLARES_METHOD** -> gui.prb_control.items.prb_seqs.PrbListItem.getBadge (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.PrbListItem - **DECLARES_METHOD** -> gui.prb_control.items.prb_seqs.PrbListItem.getCensoredComment (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.PrbListItem - **DECLARES_METHOD** -> gui.prb_control.items.prb_seqs.PrbListItem.getCreatorFullName (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.BadgesHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.prb_seqs.BadgesHelper - **DECLARES_METHOD** -> gui.prb_control.items.prb_seqs.BadgesHelper._BadgesHelper__getSelectedBadges (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.BadgesHelper - **DECLARES_METHOD** -> gui.prb_control.items.prb_seqs.BadgesHelper._BadgesHelper__getBadgeID (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.BadgesHelper - **DECLARES_METHOD** -> gui.prb_control.items.prb_seqs.BadgesHelper._BadgesHelper__getBadgeExtraInfo (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.BadgesHelper - **DECLARES_METHOD** -> gui.prb_control.items.prb_seqs.BadgesHelper.getBadge (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.AutoInviteItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.prb_seqs - **IMPORTS** -> time (Runtime module namespace reference)
- gui.prb_control.items.prb_seqs.PlayerPrbInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.prb_seqs.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.prb_seqs.PlayerPrbInfo.isReady (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.prb_seqs.PlayerPrbInfo.getEnhancementModules (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.prb_seqs.PlayerPrbInfo.getBadge (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.prb_seqs.PlayerPrbInfo.getVehicle (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.prb_seqs.PlayerPrbInfo.isCurrentPlayer (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.prb_seqs.PlayerPrbInfo.isOffline (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.prb_seqs.PlayerPrbInfo.getEnhancementVisibility (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.prb_seqs.PlayerPrbInfo.inBattle (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.prb_seqs.PlayerPrbInfo.isVehicleSpecified (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.prb_seqs.PlayerPrbInfo.getFullName (Runtime class dictionary)