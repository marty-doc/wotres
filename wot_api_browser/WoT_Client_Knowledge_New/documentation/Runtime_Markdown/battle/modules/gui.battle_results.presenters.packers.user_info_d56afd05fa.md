# gui.battle_results.presenters.packers.user_info

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.presenters.packers.user_info
- **Objects:** 48
- **Updated:** 2026-12-02 11:04:37

## Objects

### gui.battle_results.presenters.packers.user_info

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/presenters/packers/user_info.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "AccountInfo", 
    "DEATH_REASON_ALIVE", 
    "IBattleResultsPacker", 
    "PersonalInfo", 
    "PlayerInfo", 
    "UserNameModel", 
    "UserNames", 
    "UserStatus", 
    "_RECORD", 
    "getUserNames", 
    "isPersonalBattleResult", 
    "isRealNameVisible", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.AccountInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_packBadges", 
    "_packNames"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.user_info.UserNames"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.AccountInfo._packBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, badgeInfo, suffixBadge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.AccountInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.AccountInfo._packNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, playerInfo, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.AccountInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.DEATH_REASON_ALIVE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.IBattleResultsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "packModel", 
    "updateModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.IBattleResultsPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.IBattleResultsPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.IBattleResultsPacker.updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.IBattleResultsPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.PersonalInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.PersonalInfo.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.PersonalInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.PlayerInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_packAccountInfo", 
    "packModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.PlayerInfo._packAccountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults, vehicleSumInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.PlayerInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.PlayerInfo.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults, vehicleSumInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.PlayerInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNameModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "IGR_TYPE_BASE", 
    "IGR_TYPE_NONE", 
    "IGR_TYPE_PREMIUM", 
    "_initialize", 
    "badge", 
    "getBadgeType", 
    "getClanAbbrev", 
    "getDatabaseID", 
    "getHiddenUserName", 
    "getIgrType", 
    "getIsFakeNameVisible", 
    "getIsKilled", 
    "getIsTeamKiller", 
    "getSuffixBadgeType", 
    "getUserName", 
    "setClanAbbrev", 
    "setDatabaseID", 
    "setHiddenUserName", 
    "setIgrType", 
    "setIsFakeNameVisible", 
    "setIsKilled", 
    "setIsTeamKiller", 
    "setUserName", 
    "suffixBadge"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNameModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNameModel.badge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNameModel.getBadgeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNameModel.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNameModel.getDatabaseID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNameModel.getHiddenUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNameModel.getIgrType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNameModel.getIsFakeNameVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNameModel.getIsKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNameModel.getIsTeamKiller

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNameModel.getSuffixBadgeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNameModel.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNameModel.setClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNameModel.setDatabaseID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNameModel.setHiddenUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNameModel.setIgrType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNameModel.setIsFakeNameVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNameModel.setIsKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNameModel.setIsTeamKiller

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNameModel.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNameModel.suffixBadge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_packBadges", 
    "_packNames", 
    "_setBadges", 
    "packBaseUserNames", 
    "packFullUserNames"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNames._packBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, badgeInfo, suffixBadge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNames"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNames._packNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, playerInfo, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNames"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNames._setBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, reusable, playerDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNames"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNames.packBaseUserNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, playerInfo, vehicleInfo, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNames"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserNames.packFullUserNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, vehicleInfo, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNames"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_USER_INFO_PACKER", 
    "packUserStatus"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserStatus._USER_INFO_PACKER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.UserStatus.packUserStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults, vehicleSumInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info._RECORD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ARENA_UNIQUE_ID", 
    "AVATARS", 
    "COMMON", 
    "COMMON_BOTS", 
    "PERSONAL", 
    "PERSONAL_AVATAR", 
    "PLAYERS", 
    "TOP_LEVEL_RECORDS", 
    "VEHICLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.getUserNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (playerInfo, isPlayerRealNameVisible)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.isPersonalBattleResult

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (summarizeInfo, battleResult)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.user_info.isRealNameVisible

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, playerInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.battle_results.presenters.packers.user_info.UserNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.user_info.UserNames - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.UserNames._setBadges (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNames - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.UserNames._packNames (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNames - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.UserNames._packBadges (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNames - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.UserNames.packBaseUserNames (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNames - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.UserNames.packFullUserNames (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.PlayerInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.user_info.PlayerInfo - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.PlayerInfo._packAccountInfo (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.PlayerInfo - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.PlayerInfo.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.IBattleResultsPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.user_info.IBattleResultsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.IBattleResultsPacker.updateModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.IBattleResultsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.IBattleResultsPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.PersonalInfo - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.user_info.PersonalInfo - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.PersonalInfo.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.AccountInfo - **INHERITS** -> gui.battle_results.presenters.packers.user_info.UserNames (Runtime class __bases__)
- gui.battle_results.presenters.packers.user_info.AccountInfo - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.AccountInfo._packNames (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.AccountInfo - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.AccountInfo._packBadges (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserStatus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.user_info.UserStatus - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.UserStatus._USER_INFO_PACKER (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserStatus - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.UserStatus.packUserStatus (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_results.presenters.packers.user_info._RECORD - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.user_info.UserNameModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.user_info.UserNameModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.UserNameModel.setIsFakeNameVisible (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.UserNameModel.setUserName (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.UserNameModel.getBadgeType (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.user_info.UserNameModel.suffixBadge (Runtime property descriptor)
- gui.battle_results.presenters.packers.user_info.UserNameModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.UserNameModel.getClanAbbrev (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.UserNameModel.getIsFakeNameVisible (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.UserNameModel.setClanAbbrev (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.UserNameModel.setIgrType (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.UserNameModel.getSuffixBadgeType (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.UserNameModel.getUserName (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.UserNameModel.getIgrType (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.UserNameModel.setDatabaseID (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.UserNameModel.getDatabaseID (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.UserNameModel.setIsKilled (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.UserNameModel.getHiddenUserName (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.UserNameModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.UserNameModel.setIsTeamKiller (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.UserNameModel.getIsTeamKiller (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.UserNameModel.getIsKilled (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.user_info.UserNameModel.badge (Runtime property descriptor)
- gui.battle_results.presenters.packers.user_info.UserNameModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.user_info.UserNameModel.setHiddenUserName (Runtime class dictionary)