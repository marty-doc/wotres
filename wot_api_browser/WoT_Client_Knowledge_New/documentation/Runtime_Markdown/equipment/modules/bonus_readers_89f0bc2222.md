# bonus_readers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/bonus_readers
- **Objects:** 43
- **Updated:** 2026-12-02 10:57:51

## Objects

### bonus_readers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/bonus_readers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 104, 
  "attribute_names": [
    "ACCOUNT_DOSSIER_DICT_BLOCKS", 
    "BlueprintTypes", 
    "DOSSIER_TYPE", 
    "DailyQuestsLevels", 
    "ENTITLEMENT_OPS", 
    "EVENT_TYPE", 
    "FloatHolder", 
    "INVOICE_LIMITS", 
    "IntHolder", 
    "MAX_LOG_EXT_INFO_LEN", 
    "NON_VEH_CD", 
    "NO_CREW_SKIN_ID", 
    "ROLES_BY_SKILLS", 
    "SEASON_TYPE_BY_NAME", 
    "SeasonType", 
    "SoftException", 
    "TYPE_CHECKING", 
    "Union", 
    "_BONUS_READERS", 
    "_RESERVED_NAMES", 
    "_SUPPORTED_BONUSES", 
    "_SUPPORTED_BONUSES_IDS", 
    "_SUPPORTED_BONUSES_NAMES", 
    "_readEntitlementSection", 
    "absolute_import", 
    "base64compat", 
    "bonusReaderLimitDecorator", 
    "calendar", 
    "checkAccountDossierOperation", 
    "checkLogExtInfoLen", 
    "division", 
    "dossiers2", 
    "g_dynamicCurrenciesData", 
    "getBonusReaders", 
    "getSupportedBonuses", 
    "getSupportedBonusesIdsNames", 
    "isUniversalFragment", 
    "items", 
    "lmap", 
    "old_div", 
    "readBonusSection", 
    "readUTC", 
    "tankmen", 
    "time", 
    "timeDataToUTC", 
    "utils", 
    "validateCustomizationItem", 
    "validateCustomizationQuestToken", 
    "vehicles", 
    "viewitems", 
    "xrange"
  ]
}

### bonus_readers.BlueprintTypes

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "blueprints.BlueprintTypes.BlueprintTypes"
}

### bonus_readers.DOSSIER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ACCOUNT", 
    "CLAN", 
    "CLUB", 
    "FORTIFIED_REGIONS", 
    "RATED7X7", 
    "TANKMAN", 
    "VEHICLE"
  ], 
  "bases": []
}

### bonus_readers.DailyQuestsLevels

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "BONUS", 
    "DAILY", 
    "DAILY_SIMPLE", 
    "EASY", 
    "EPIC", 
    "HARD", 
    "MEDIUM", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### bonus_readers.ENTITLEMENT_OPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "CONSUME", 
    "CONSUME_ALL", 
    "FORCED_CONSUME", 
    "FORCED_GRANT", 
    "GRANT", 
    "GRANT_ALL"
  ], 
  "bases": []
}

### bonus_readers.EVENT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ACTION", 
    "BATTLE_QUEST", 
    "C11N_PROGRESSION", 
    "ELEN_QUEST", 
    "GROUP", 
    "HANGAR_QUEST", 
    "LAST", 
    "LIKE_BATTLE_QUESTS", 
    "LIKE_TOKEN_QUESTS", 
    "MISC_DATA_RANGE", 
    "MOTIVE_QUEST", 
    "NAME_TO_TYPE", 
    "NT_QUEST", 
    "ONE_BONUS_QUEST", 
    "PERSONAL_MISSION", 
    "PERSONAL_QUEST", 
    "POTAPOV_QUEST", 
    "QUESTS_WITH_SHOP_BUTTON", 
    "QUEST_RANGE", 
    "QUEST_USE_FOR_C11N_PROGRESS", 
    "QUEST_WITHOUT_DYNAMIC_UPDATE", 
    "QUEST_WITH_DYNAMIC_CLIENT_DATA", 
    "RANKED_QUEST", 
    "REF_SYSTEM_QUEST_DEPRECATED", 
    "SHARED_QUESTS", 
    "TOKEN_QUEST", 
    "TUTORIAL", 
    "TYPE_TO_NAME"
  ], 
  "bases": []
}

**Additional Topics:** Events and Handlers

### bonus_readers.FloatHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "as_integer_ratio", 
    "fromhex", 
    "hex", 
    "isMaterialized", 
    "is_integer", 
    "materialize", 
    "newval", 
    "rate"
  ], 
  "bases": [
    "__builtin__.float"
  ]
}

### bonus_readers.FloatHolder.as_integer_ratio

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bonus_readers.FloatHolder"
}

### bonus_readers.FloatHolder.fromhex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, s)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bonus_readers.FloatHolder"
}

### bonus_readers.FloatHolder.hex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bonus_readers.FloatHolder"
}

### bonus_readers.FloatHolder.isMaterialized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bonus_readers.FloatHolder"
}

**Additional Topics:** Graphics and Rendering

### bonus_readers.FloatHolder.is_integer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bonus_readers.FloatHolder"
}

### bonus_readers.FloatHolder.materialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, substitutions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bonus_readers.FloatHolder"
}

**Additional Topics:** Graphics and Rendering

### bonus_readers.INVOICE_LIMITS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BATTLE_PASS_POINTS", 
    "BERTHS_MAX", 
    "BLUEPRINTS_MAX", 
    "BPCOIN_MAX", 
    "CREDITS_MAX", 
    "CREW_SKINS", 
    "CRYSTAL_MAX", 
    "ENTITLEMENTS_MAX", 
    "EQUIP_COIN_MAX", 
    "EVENT_COIN_MAX", 
    "FORT_RESOURCE_MAX", 
    "FREEXP_MAX", 
    "GOLD_MAX", 
    "GOODIES_MAX", 
    "NON_PERMANENT_CUST_MAX", 
    "PERMANENT_CUST_MAX", 
    "PREMIUM_DAYS_MAX", 
    "RANKED_BONUS_BATTLES_MAX", 
    "RANKED_DAILY_BATTLES_MAX", 
    "SLOTS_MAX", 
    "TMAN_FREEXP_MAX", 
    "TMAN_SKILLS_MAX", 
    "TOKENS_MAX"
  ], 
  "bases": []
}

**Additional Topics:** Sound and Audio

### bonus_readers.IntHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 56, 
  "attribute_names": [
    "bit_length", 
    "isMaterialized", 
    "materialize", 
    "newval", 
    "rate"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

### bonus_readers.IntHolder.bit_length

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bonus_readers.IntHolder"
}

### bonus_readers.IntHolder.isMaterialized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bonus_readers.IntHolder"
}

**Additional Topics:** Graphics and Rendering

### bonus_readers.IntHolder.materialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, substitutions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bonus_readers.IntHolder"
}

**Additional Topics:** Graphics and Rendering

### bonus_readers.MAX_LOG_EXT_INFO_LEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

255

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### bonus_readers.NON_VEH_CD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### bonus_readers.NO_CREW_SKIN_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills

### bonus_readers.SeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "COMMON_SEASONS", 
    "DESERT", 
    "EVENT", 
    "RANGE", 
    "REGULAR", 
    "SEASONS", 
    "SUMMER", 
    "UNDEFINED", 
    "WINTER", 
    "fromArenaKind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### bonus_readers.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bonus_readers.SeasonType"
}

**Additional Topics:** Battle Logic

### bonus_readers.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Logging and Diagnostics

### bonus_readers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### bonus_readers.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bonus_readers._readEntitlementSection

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### bonus_readers.bonusReaderLimitDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (invoiceLimit, readFunction)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### bonus_readers.checkAccountDossierOperation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierType, blockName, recordName, opType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### bonus_readers.checkLogExtInfoLen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (info, infoName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bonus_readers.getBonusReaders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusTypes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bonus_readers.getSupportedBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bonus_readers.getSupportedBonusesIdsNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bonus_readers.isUniversalFragment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (maybeFragment)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bonus_readers.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Maps and Environment

### bonus_readers.old_div

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bonus_readers.readBonusSection

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### bonus_readers.readUTC

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bonus_readers.timeDataToUTC

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bonus_readers.validateCustomizationItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (custData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Security and Validation

### bonus_readers.validateCustomizationQuestToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (id, token)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Missions and Objectives, Security and Validation

### bonus_readers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### bonus_readers.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- bonus_readers.IntHolder - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- bonus_readers.IntHolder - **DECLARES_METHOD** -> bonus_readers.IntHolder.bit_length (Runtime class dictionary)
- bonus_readers.IntHolder - **DECLARES_METHOD** -> bonus_readers.IntHolder.materialize (Runtime class dictionary)
- bonus_readers.IntHolder - **DECLARES_METHOD** -> bonus_readers.IntHolder.isMaterialized (Runtime class dictionary)
- bonus_readers.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- bonus_readers.SeasonType - **DECLARES_METHOD** -> bonus_readers.SeasonType.fromArenaKind (Runtime class dictionary)
- bonus_readers.DailyQuestsLevels - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- bonus_readers - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- bonus_readers.FloatHolder - **INHERITS** -> __builtin__.float (Runtime class __bases__)
- bonus_readers.FloatHolder - **DECLARES_METHOD** -> bonus_readers.FloatHolder.as_integer_ratio (Runtime class dictionary)
- bonus_readers.FloatHolder - **DECLARES_METHOD** -> bonus_readers.FloatHolder.hex (Runtime class dictionary)
- bonus_readers.FloatHolder - **DECLARES_METHOD** -> bonus_readers.FloatHolder.fromhex (Runtime class dictionary)
- bonus_readers.FloatHolder - **DECLARES_METHOD** -> bonus_readers.FloatHolder.materialize (Runtime class dictionary)
- bonus_readers.FloatHolder - **DECLARES_METHOD** -> bonus_readers.FloatHolder.is_integer (Runtime class dictionary)
- bonus_readers.FloatHolder - **DECLARES_METHOD** -> bonus_readers.FloatHolder.isMaterialized (Runtime class dictionary)
- bonus_readers.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- bonus_readers - **IMPORTS** -> items.utils (Runtime module namespace reference)
- bonus_readers - **IMPORTS** -> calendar (Runtime module namespace reference)
- bonus_readers - **IMPORTS** -> py2to3.compat.base64compat (Runtime module namespace reference)
- bonus_readers - **EXPOSES_RUNTIME_INSTANCE** -> blueprints.BlueprintTypes.BlueprintTypes (Instance found in module global namespace)
- bonus_readers - **IMPORTS** -> dossiers2 (Runtime module namespace reference)
- bonus_readers.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- bonus_readers - **IMPORTS** -> items (Runtime module namespace reference)
- bonus_readers - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- bonus_readers - **IMPORTS** -> time (Runtime module namespace reference)