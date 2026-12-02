# prebattle_shared

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/prebattle_shared
- **Objects:** 31
- **Updated:** 2026-12-02 11:22:30

## Objects

### prebattle_shared

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/prebattle_shared.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "AmmoIterator", 
    "BadgesCommon", 
    "IGR_TYPE", 
    "IS_DEVELOPMENT", 
    "ITEM_TYPES", 
    "LIMIT_DEFAULTS", 
    "LOG_DEBUG", 
    "PREBATTLE_ACCOUNT_STATE", 
    "PREBATTLE_ROLE", 
    "PrebattleSettings", 
    "SETTING_DEFAULTS", 
    "TeamLimits", 
    "VEHICLE_CLASSES", 
    "_collectCurrentReplaceableVehicleComponents", 
    "absolute_import", 
    "decodeRoster", 
    "encodeRoster", 
    "getClanWarsExtraEquipments", 
    "isObserver", 
    "isTeamValid", 
    "isVehicleValid", 
    "lfilter", 
    "nations", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables

### prebattle_shared.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### prebattle_shared.AmmoIterator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### prebattle_shared.AmmoIterator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "prebattle_shared.AmmoIterator"
}

**Additional Topics:** Equipment and Consumables

### prebattle_shared.BadgesCommon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_BADGES_EXTRA_INFO", 
    "_BADGE_IDS", 
    "_BADGE_IDS_LEN_FORMAT", 
    "_getBadgeIDsFormat", 
    "_packLen", 
    "_unpackLen", 
    "getExtraInfo", 
    "packPlayerBadges", 
    "selectedBadgesEmpty", 
    "unpackPlayerBadges"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### prebattle_shared.BadgesCommon._getBadgeIDsFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (badgesLen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "prebattle_shared.BadgesCommon"
}

**Additional Topics:** Equipment and Consumables

### prebattle_shared.BadgesCommon._packLen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (lenValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "prebattle_shared.BadgesCommon"
}

**Additional Topics:** Equipment and Consumables

### prebattle_shared.BadgesCommon._unpackLen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedData, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "prebattle_shared.BadgesCommon"
}

**Additional Topics:** Equipment and Consumables

### prebattle_shared.BadgesCommon.getExtraInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "prebattle_shared.BadgesCommon"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### prebattle_shared.BadgesCommon.packPlayerBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (badgesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "prebattle_shared.BadgesCommon"
}

**Additional Topics:** Equipment and Consumables

### prebattle_shared.BadgesCommon.selectedBadgesEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "prebattle_shared.BadgesCommon"
}

**Additional Topics:** Equipment and Consumables

### prebattle_shared.BadgesCommon.unpackPlayerBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedData, initialOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "prebattle_shared.BadgesCommon"
}

**Additional Topics:** Equipment and Consumables

### prebattle_shared.IGR_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BASE", 
    "NONE", 
    "PREMIUM", 
    "RANGE"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### prebattle_shared.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### prebattle_shared.ITEM_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

**Additional Topics:** Equipment and Consumables

### prebattle_shared.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### prebattle_shared.PREBATTLE_ACCOUNT_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AFK", 
    "IN_BATTLE", 
    "MAIN_STATE_MASK", 
    "NOT_READY", 
    "OFFLINE", 
    "READY", 
    "UNKNOWN"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### prebattle_shared.PREBATTLE_ROLE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ASSIGNMENT_1", 
    "ASSIGNMENT_1_2", 
    "ASSIGNMENT_2", 
    "CHANGE_ARENA", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_GAMEPLAYSMASK", 
    "INVITE", 
    "KICK_1", 
    "KICK_2", 
    "OPEN_CLOSE", 
    "SEE_1", 
    "SEE_2", 
    "SELF_ASSIGNMENT_1", 
    "SELF_ASSIGNMENT_2", 
    "SQUAD_CREATOR", 
    "SQUAD_DEFAULT", 
    "TEAM_READY_1", 
    "TEAM_READY_2", 
    "TRAINING_CREATOR", 
    "TRAINING_DEFAULT"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### prebattle_shared.PrebattleSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getTeamLimits"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### prebattle_shared.PrebattleSettings.getTeamLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "prebattle_shared.PrebattleSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### prebattle_shared.TeamLimits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### prebattle_shared._collectCurrentReplaceableVehicleComponents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### prebattle_shared.decodeRoster

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (roster)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### prebattle_shared.encodeRoster

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (team, assigned)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### prebattle_shared.getClanWarsExtraEquipments

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (clansEquipments, joinedAccountsDBIDs, prebattleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Clans and Team Play

### prebattle_shared.isObserver

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### prebattle_shared.isTeamValid

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (accountsInfo, limits)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### prebattle_shared.isVehicleValid

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr, vehAmmo, limits)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### prebattle_shared.lfilter

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### prebattle_shared.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### prebattle_shared.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- prebattle_shared.AmmoIterator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- prebattle_shared.AmmoIterator - **DECLARES_METHOD** -> prebattle_shared.AmmoIterator.next (Runtime class dictionary)
- prebattle_shared.TeamLimits - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- prebattle_shared.PrebattleSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- prebattle_shared.PrebattleSettings - **DECLARES_METHOD** -> prebattle_shared.PrebattleSettings.getTeamLimits (Runtime class dictionary)
- prebattle_shared.BadgesCommon - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- prebattle_shared.BadgesCommon - **DECLARES_METHOD** -> prebattle_shared.BadgesCommon.selectedBadgesEmpty (Runtime class dictionary)
- prebattle_shared.BadgesCommon - **DECLARES_METHOD** -> prebattle_shared.BadgesCommon.unpackPlayerBadges (Runtime class dictionary)
- prebattle_shared.BadgesCommon - **DECLARES_METHOD** -> prebattle_shared.BadgesCommon._packLen (Runtime class dictionary)
- prebattle_shared.BadgesCommon - **DECLARES_METHOD** -> prebattle_shared.BadgesCommon._getBadgeIDsFormat (Runtime class dictionary)
- prebattle_shared.BadgesCommon - **DECLARES_METHOD** -> prebattle_shared.BadgesCommon.packPlayerBadges (Runtime class dictionary)
- prebattle_shared.BadgesCommon - **DECLARES_METHOD** -> prebattle_shared.BadgesCommon._unpackLen (Runtime class dictionary)
- prebattle_shared.BadgesCommon - **DECLARES_METHOD** -> prebattle_shared.BadgesCommon.getExtraInfo (Runtime class dictionary)
- prebattle_shared - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- prebattle_shared - **IMPORTS** -> nations (Runtime module namespace reference)
- prebattle_shared - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- prebattle_shared - **IMPORTS** -> typing (Runtime module namespace reference)