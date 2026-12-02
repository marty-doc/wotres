# gui.battle_results.reusable.avatars

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.reusable.avatars
- **Objects:** 34
- **Updated:** 2026-12-02 11:04:39

## Objects

### gui.battle_results.reusable.avatars

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/reusable/avatars.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AvatarInfo", 
    "AvatarsInfo", 
    "ReusableInfoFactory", 
    "buildBadge", 
    "getSelectedByLayout", 
    "shared", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.AvatarInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_AvatarInfo__accRank", 
    "_AvatarInfo__avatarDamageDealt", 
    "_AvatarInfo__avatarDamaged", 
    "_AvatarInfo__avatarKills", 
    "_AvatarInfo__badge", 
    "_AvatarInfo__badgesInfo", 
    "_AvatarInfo__extInfo", 
    "_AvatarInfo__fairplayViolations", 
    "_AvatarInfo__prevAccRank", 
    "_AvatarInfo__suffixBadge", 
    "_AvatarInfo__totalDamaged", 
    "accRank", 
    "avatarDamageDealt", 
    "avatarDamaged", 
    "avatarKills", 
    "badge", 
    "extensionInfo", 
    "getFullBadgeInfo", 
    "hasPenalties", 
    "prevAccRank", 
    "suffixBadge", 
    "totalDamaged"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared.ItemInfo"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.AvatarInfo.accRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.avatars.AvatarInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.AvatarInfo.avatarDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.avatars.AvatarInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.AvatarInfo.avatarDamaged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.avatars.AvatarInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.AvatarInfo.avatarKills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.avatars.AvatarInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.AvatarInfo.badge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.avatars.AvatarInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.AvatarInfo.extensionInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.avatars.AvatarInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.AvatarInfo.getFullBadgeInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.avatars.AvatarInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.AvatarInfo.hasPenalties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.avatars.AvatarInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.AvatarInfo.prevAccRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.avatars.AvatarInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.AvatarInfo.suffixBadge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.avatars.AvatarInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.AvatarInfo.totalDamaged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.avatars.AvatarInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.AvatarsInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_AvatarsInfo__avatars", 
    "_AvatarsInfo__bonusType", 
    "getAvatarInfo"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared.UnpackedInfo"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.AvatarsInfo.getAvatarInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.avatars.AvatarsInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.ReusableInfoFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "Keys", 
    "_ReusableInfoFactory__default", 
    "_ReusableInfoFactory__getForBonusType", 
    "_ReusableInfoFactory__infoForBonusType", 
    "addForBonusType", 
    "avatarInfoForBonusType", 
    "avatarsInfoForBonusType", 
    "commonInfoForBonusType", 
    "fairplayViolationForBonusType", 
    "personalInfoForBonusType", 
    "playerInfoForBonusType", 
    "playersInfoForBonusType", 
    "setDefaults", 
    "squadBonusInfoForBonusType", 
    "teamBasesInfoForBonusType", 
    "vehicleDetailedInfoForBonusType", 
    "vehicleSummarizeInfoForBonusType", 
    "vehiclesInfoForBonusType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.ReusableInfoFactory.Keys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.ReusableInfoFactory._ReusableInfoFactory__getForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.ReusableInfoFactory.addForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType, key, infoCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.ReusableInfoFactory.avatarInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.ReusableInfoFactory.avatarsInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.ReusableInfoFactory.commonInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.ReusableInfoFactory.fairplayViolationForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.ReusableInfoFactory.personalInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.ReusableInfoFactory.playerInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.ReusableInfoFactory.playersInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.ReusableInfoFactory.setDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, defaults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.ReusableInfoFactory.squadBonusInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.ReusableInfoFactory.teamBasesInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.ReusableInfoFactory.vehicleDetailedInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.avatars.ReusableInfoFactory.vehicleSummarizeInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.avatars.ReusableInfoFactory.vehiclesInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.avatars.buildBadge

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.reusable.avatars.getSelectedByLayout

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (badgesIDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.battle_results.reusable.avatars.AvatarsInfo - **INHERITS** -> gui.battle_results.reusable.shared.UnpackedInfo (Runtime class __bases__)
- gui.battle_results.reusable.avatars.AvatarsInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.avatars.AvatarsInfo.getAvatarInfo (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.avatars.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.avatars.ReusableInfoFactory.playersInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.avatars.ReusableInfoFactory.vehiclesInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.avatars.ReusableInfoFactory._ReusableInfoFactory__getForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.avatars.ReusableInfoFactory.fairplayViolationForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.avatars.ReusableInfoFactory.squadBonusInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.avatars.ReusableInfoFactory.vehicleSummarizeInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.avatars.ReusableInfoFactory.avatarsInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.avatars.ReusableInfoFactory.setDefaults (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.avatars.ReusableInfoFactory.commonInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.avatars.ReusableInfoFactory.Keys (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.avatars.ReusableInfoFactory.playerInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.avatars.ReusableInfoFactory.addForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.avatars.ReusableInfoFactory.avatarInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.avatars.ReusableInfoFactory.personalInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.avatars.ReusableInfoFactory.teamBasesInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.avatars.ReusableInfoFactory.vehicleDetailedInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.AvatarInfo - **INHERITS** -> gui.battle_results.reusable.shared.ItemInfo (Runtime class __bases__)
- gui.battle_results.reusable.avatars.AvatarInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.avatars.AvatarInfo.avatarKills (Runtime property descriptor)
- gui.battle_results.reusable.avatars.AvatarInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.avatars.AvatarInfo.hasPenalties (Runtime class dictionary)
- gui.battle_results.reusable.avatars.AvatarInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.avatars.AvatarInfo.suffixBadge (Runtime property descriptor)
- gui.battle_results.reusable.avatars.AvatarInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.avatars.AvatarInfo.totalDamaged (Runtime property descriptor)
- gui.battle_results.reusable.avatars.AvatarInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.avatars.AvatarInfo.extensionInfo (Runtime property descriptor)
- gui.battle_results.reusable.avatars.AvatarInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.avatars.AvatarInfo.prevAccRank (Runtime property descriptor)
- gui.battle_results.reusable.avatars.AvatarInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.avatars.AvatarInfo.avatarDamaged (Runtime property descriptor)
- gui.battle_results.reusable.avatars.AvatarInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.avatars.AvatarInfo.accRank (Runtime property descriptor)
- gui.battle_results.reusable.avatars.AvatarInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.avatars.AvatarInfo.avatarDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.avatars.AvatarInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.avatars.AvatarInfo.getFullBadgeInfo (Runtime class dictionary)
- gui.battle_results.reusable.avatars.AvatarInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.avatars.AvatarInfo.badge (Runtime property descriptor)
- gui.battle_results.reusable.avatars - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_results.reusable.avatars - **IMPORTS** -> gui.battle_results.reusable.shared (Runtime module namespace reference)