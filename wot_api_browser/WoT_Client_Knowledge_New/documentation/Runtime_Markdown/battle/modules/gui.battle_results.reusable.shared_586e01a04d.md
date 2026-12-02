# gui.battle_results.reusable.shared

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.reusable.shared
- **Objects:** 210
- **Updated:** 2026-12-02 11:04:41

## Objects

### gui.battle_results.reusable.shared

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/reusable/shared.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "CRIT_MASK_SUB_TYPES", 
    "DB_ID_TO_RECORD", 
    "DEATH_REASON_ALIVE", 
    "FairplayViolationsInfo", 
    "ItemInfo", 
    "LOG_CURRENT_EXCEPTION", 
    "MARK_OF_MASTERY", 
    "TeamBasesInfo", 
    "UnpackedInfo", 
    "Vehicle", 
    "VehicleDetailedInfo", 
    "VehicleSummarizeInfo", 
    "_VehicleInfo", 
    "achievements", 
    "critsParserGenerator", 
    "findFirst", 
    "functools", 
    "getAchievementFactory", 
    "getFairPlayViolationName", 
    "layouts", 
    "makeAchievementFromPersonal", 
    "makeCritsInfo", 
    "makeMarkOfMasteryFromPersonal", 
    "no_key_error", 
    "operator", 
    "sort_keys", 
    "unionCritsInfo", 
    "vehicles_core"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.CRIT_MASK_SUB_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "CRITICAL_DEVICES", 
    "DESTROYED_DEVICES", 
    "DESTROYED_TANKMENS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.DEATH_REASON_ALIVE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.FairplayViolationsInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_penaltiesInPercent", 
    "_penaltiesMask", 
    "_violationsMask", 
    "_warningsMask", 
    "getPenaltyDetails", 
    "getPenaltyName", 
    "getViolationName", 
    "getWarningName", 
    "hasPenalties", 
    "hasViolations", 
    "hasWarnings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.FairplayViolationsInfo.getPenaltyDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.shared.FairplayViolationsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.FairplayViolationsInfo.getPenaltyName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.shared.FairplayViolationsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.FairplayViolationsInfo.getViolationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.shared.FairplayViolationsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.FairplayViolationsInfo.getWarningName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.shared.FairplayViolationsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_results.reusable.shared.FairplayViolationsInfo.hasPenalties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.shared.FairplayViolationsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.FairplayViolationsInfo.hasViolations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.shared.FairplayViolationsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.FairplayViolationsInfo.hasWarnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.shared.FairplayViolationsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_results.reusable.shared.ItemInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ItemInfo__wasInBattle", 
    "wasInBattle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.ItemInfo.wasInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.ItemInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_results.reusable.shared.MARK_OF_MASTERY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

markOfMastery

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.TeamBasesInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_TeamBasesInfo__capturePoints", 
    "_TeamBasesInfo__droppedCapturePoints", 
    "capturePoints", 
    "droppedCapturePoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.TeamBasesInfo.capturePoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.TeamBasesInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.TeamBasesInfo.droppedCapturePoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.TeamBasesInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.UnpackedInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_UnpackedInfo__unpackedItemsIDs", 
    "_addUnpackedItemID", 
    "getNumberOfUnpackedItems", 
    "hasUnpackedItems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.UnpackedInfo._addUnpackedItemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.shared.UnpackedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.UnpackedInfo.getNumberOfUnpackedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.shared.UnpackedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.UnpackedInfo.hasUnpackedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.shared.UnpackedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.VehicleDetailedInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 113, 
  "attribute_names": [
    "_achievedLevel", 
    "_achievementsIDs", 
    "_artilleryFortEquipDamageDealt", 
    "_capturePoints", 
    "_critsInfo", 
    "_damageAssistedRadio", 
    "_damageAssistedStun", 
    "_damageAssistedTrack", 
    "_damageBlockedByArmor", 
    "_damageDealt", 
    "_damaged", 
    "_deathCount", 
    "_destructiblesDamageDealt", 
    "_destructiblesNumDestroyed", 
    "_directEnemyHits", 
    "_directHits", 
    "_directHitsReceived", 
    "_droppedCapturePoints", 
    "_equipmentDamageAssisted", 
    "_equipmentDamageDealt", 
    "_explosionHits", 
    "_explosionHitsReceived", 
    "_fire", 
    "_isKilledByTeamKiller", 
    "_isTeamKiller", 
    "_killerID", 
    "_kills", 
    "_mileage", 
    "_noDamageDirectHitsReceived", 
    "_numDefended", 
    "_numRecovered", 
    "_piercingEnemyHits", 
    "_piercings", 
    "_piercingsReceived", 
    "_respawns", 
    "_rickochetsReceived", 
    "_rollouts", 
    "_setSharedRecords", 
    "_shots", 
    "_sniperDamageDealt", 
    "_spotted", 
    "_stunDuration", 
    "_stunNum", 
    "_targetKills", 
    "_tdamageDealt", 
    "_tkills", 
    "_vehicle", 
    "_vehicleNumCaptured", 
    "_xp", 
    "_xpForAssist", 
    "_xpForAttack", 
    "_xpOther", 
    "_xpPenalty", 
    "achievedLevel", 
    "achievementsIDs", 
    "artilleryFortEquipDamageDealt", 
    "capturePoints", 
    "critsCount", 
    "critsInfo", 
    "damageAssisted", 
    "damageAssistedRadio", 
    "damageAssistedStun", 
    "damageAssistedTrack", 
    "damageBlockedByArmor", 
    "damageDealt", 
    "damaged", 
    "deathCount", 
    "destructiblesDamageDealt", 
    "directEnemyHits", 
    "directHits", 
    "directHitsReceived", 
    "droppedCapturePoints", 
    "equipmentDamageAssisted", 
    "equipmentDamageDealt", 
    "explosionHits", 
    "explosionHitsReceived", 
    "haveInteractionDetails", 
    "isKilledByTeamKiller", 
    "isTeamKiller", 
    "killerID", 
    "kills", 
    "makeForEnemy", 
    "makeForVehicle", 
    "mileage", 
    "noDamageDirectHitsReceived", 
    "numCaptured", 
    "numDefended", 
    "numDestroyed", 
    "numRecovered", 
    "piercingEnemyHits", 
    "piercings", 
    "piercingsReceived", 
    "respawns", 
    "rickochetsReceived", 
    "rollouts", 
    "shots", 
    "sniperDamageDealt", 
    "spotted", 
    "stunDuration", 
    "stunNum", 
    "targetKills", 
    "tdamageDealt", 
    "tkills", 
    "vehicle", 
    "xp", 
    "xpForAssist", 
    "xpForAttack", 
    "xpOther", 
    "xpPenalty"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared._VehicleInfo"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo._setSharedRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, info, records)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.achievedLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.achievementsIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.artilleryFortEquipDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.VehicleDetailedInfo.capturePoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.critsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.critsInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.damageAssisted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.damageAssistedRadio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.damageAssistedStun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.damageAssistedTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.damageBlockedByArmor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Armor and Protection, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.VehicleDetailedInfo.damageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.damaged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.deathCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.destructiblesDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.directEnemyHits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.directHits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.directHitsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.droppedCapturePoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.equipmentDamageAssisted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.equipmentDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.explosionHits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.explosionHitsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.haveInteractionDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.isKilledByTeamKiller

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.isTeamKiller

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.killerID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.kills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.makeForEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.makeForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.mileage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.noDamageDirectHitsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.numCaptured

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.numDefended

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.numDestroyed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.numRecovered

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.piercingEnemyHits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.piercings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.piercingsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.respawns

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.rickochetsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.rollouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.shots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.sniperDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.VehicleDetailedInfo.spotted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.stunDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.stunNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.targetKills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.tdamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.tkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.xpForAssist

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.xpForAttack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.xpOther

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleDetailedInfo.xpPenalty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "_VehicleSummarizeInfo__avatar", 
    "_VehicleSummarizeInfo__vehicles", 
    "_accumulate", 
    "_collectToDict", 
    "_collectToSet", 
    "_findFirstNoZero", 
    "_findMaxInt", 
    "_getAtrributeGenerator", 
    "achievementsIDs", 
    "addAvatarInfo", 
    "addVehicleInfo", 
    "artilleryFortEquipDamageDealt", 
    "avatar", 
    "capturePoints", 
    "critsCount", 
    "critsInfo", 
    "damageAssisted", 
    "damageAssistedRadio", 
    "damageAssistedStun", 
    "damageAssistedTrack", 
    "damageBlockedByArmor", 
    "damageDealt", 
    "damaged", 
    "deathCount", 
    "deathReason", 
    "destructiblesDamageDealt", 
    "directEnemyHits", 
    "directHits", 
    "directHitsReceived", 
    "droppedCapturePoints", 
    "equipmentDamageAssisted", 
    "equipmentDamageDealt", 
    "explosionHits", 
    "explosionHitsReceived", 
    "getAchievements", 
    "getVehiclesIterator", 
    "isKilledByTeamKiller", 
    "isTeamKiller", 
    "killerID", 
    "kills", 
    "mileage", 
    "noDamageDirectHitsReceived", 
    "numCaptured", 
    "numDefended", 
    "numDestroyed", 
    "numRecovered", 
    "piercingEnemyHits", 
    "piercings", 
    "piercingsReceived", 
    "respawns", 
    "rickochetsReceived", 
    "rollouts", 
    "shots", 
    "sniperDamageDealt", 
    "spotted", 
    "stunDuration", 
    "stunNum", 
    "targetKills", 
    "tdamageDealt", 
    "tkills", 
    "vehicle", 
    "vehicles", 
    "xp", 
    "xpForAssist", 
    "xpForAttack", 
    "xpOther", 
    "xpPenalty"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared._VehicleInfo"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo._accumulate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo._collectToDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo._collectToSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo._findFirstNoZero

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo._findMaxInt

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo._getAtrributeGenerator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.achievementsIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.addAvatarInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.artilleryFortEquipDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.avatar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.capturePoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.critsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.critsInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.damageAssisted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.damageAssistedRadio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.damageAssistedStun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.damageAssistedTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.damageBlockedByArmor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Armor and Protection, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.damageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.damaged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.deathCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.deathReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.destructiblesDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.directEnemyHits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.directHits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.directHitsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.droppedCapturePoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.equipmentDamageAssisted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.equipmentDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.explosionHits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.explosionHitsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.getAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.getVehiclesIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.isKilledByTeamKiller

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.isTeamKiller

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.killerID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.kills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.mileage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.noDamageDirectHitsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.numCaptured

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.numDefended

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.numDestroyed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.numRecovered

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.piercingEnemyHits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.piercings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.piercingsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.respawns

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.rickochetsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.rollouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.shots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.sniperDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.spotted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.stunDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.stunNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.targetKills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.tdamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.tkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.xpForAssist

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.xpForAttack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.xpOther

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.xpPenalty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.shared._VehicleInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 61, 
  "attribute_names": [
    "_deathReason", 
    "_player", 
    "_vehicleID", 
    "achievementsIDs", 
    "artilleryFortEquipDamageDealt", 
    "capturePoints", 
    "critsCount", 
    "critsInfo", 
    "damageAssisted", 
    "damageAssistedRadio", 
    "damageAssistedStun", 
    "damageAssistedTrack", 
    "damageBlockedByArmor", 
    "damageDealt", 
    "damaged", 
    "deathCount", 
    "deathReason", 
    "destructiblesDamageDealt", 
    "directHits", 
    "directHitsReceived", 
    "droppedCapturePoints", 
    "equipmentDamageAssisted", 
    "equipmentDamageDealt", 
    "explosionHits", 
    "explosionHitsReceived", 
    "getOrderByClass", 
    "isKilledByTeamKiller", 
    "isTeamKiller", 
    "killerID", 
    "kills", 
    "mileage", 
    "noDamageDirectHitsReceived", 
    "numCaptured", 
    "numDefended", 
    "numDestroyed", 
    "numRecovered", 
    "piercings", 
    "piercingsReceived", 
    "player", 
    "respawns", 
    "rickochetsReceived", 
    "rollouts", 
    "shots", 
    "sniperDamageDealt", 
    "spotted", 
    "stunDuration", 
    "stunNum", 
    "targetKills", 
    "tdamageDealt", 
    "tkills", 
    "vehicle", 
    "vehicleID", 
    "xp", 
    "xpForAssist", 
    "xpForAttack", 
    "xpOther", 
    "xpPenalty"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.achievementsIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.reusable.shared._VehicleInfo.artilleryFortEquipDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Damage and Destruction, Equipment and Consumables

### gui.battle_results.reusable.shared._VehicleInfo.capturePoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.critsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.critsInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.damageAssisted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.damageAssistedRadio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.damageAssistedStun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.damageAssistedTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.damageBlockedByArmor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Armor and Protection, Damage and Destruction, Equipment and Consumables

### gui.battle_results.reusable.shared._VehicleInfo.damageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.damaged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.deathCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.deathReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.destructiblesDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.directHits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.directHitsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.droppedCapturePoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.equipmentDamageAssisted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Equipment and Consumables, Vehicles, Damage and Destruction, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.equipmentDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Equipment and Consumables, Vehicles, Damage and Destruction, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.explosionHits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Visual Effects, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.explosionHitsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Visual Effects, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.getOrderByClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.isKilledByTeamKiller

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.isTeamKiller

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.killerID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.kills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.mileage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.noDamageDirectHitsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.numCaptured

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.numDefended

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.numDestroyed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.numRecovered

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.piercings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Penetration and Ricochets

### gui.battle_results.reusable.shared._VehicleInfo.piercingsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Penetration and Ricochets

### gui.battle_results.reusable.shared._VehicleInfo.player

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.respawns

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.rickochetsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.rollouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.shots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.sniperDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Damage and Destruction, Equipment and Consumables

### gui.battle_results.reusable.shared._VehicleInfo.spotted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Detection and Visibility, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.stunDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.stunNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.targetKills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.tdamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.tkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.vehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles

### gui.battle_results.reusable.shared._VehicleInfo.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.xpForAssist

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.xpForAttack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.xpOther

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared._VehicleInfo.xpPenalty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.critsParserGenerator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mask)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.getAchievementFactory

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.reusable.shared.getFairPlayViolationName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (violationsMask)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.makeAchievementFromPersonal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (results)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.reusable.shared.makeCritsInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.makeMarkOfMasteryFromPersonal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (results)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.no_key_error

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.reusable.shared.unionCritsInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (destination, source)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.battle_results.reusable.shared - **IMPORTS** -> dossiers2.ui.achievements (Runtime module namespace reference)
- gui.battle_results.reusable.shared - **IMPORTS** -> functools (Runtime module namespace reference)
- gui.battle_results.reusable.shared._VehicleInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.spotted (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.damageAssistedTrack (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.killerID (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.isTeamKiller (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.piercingsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.sniperDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.damageAssistedRadio (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.rickochetsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.stunDuration (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.piercings (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.damageBlockedByArmor (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.xp (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.droppedCapturePoints (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.critsInfo (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.damageAssisted (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.directHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.equipmentDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.vehicleID (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.rollouts (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.explosionHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.deathReason (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.capturePoints (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.numRecovered (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.damageAssistedStun (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.explosionHits (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.isKilledByTeamKiller (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.vehicle (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.xpOther (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.achievementsIDs (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.targetKills (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.mileage (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.numDestroyed (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.kills (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.damaged (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.numCaptured (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.artilleryFortEquipDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.noDamageDirectHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.tdamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.shared._VehicleInfo.getOrderByClass (Runtime class dictionary)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.xpForAttack (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.player (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.tkills (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.xpForAssist (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.damageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.destructiblesDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.xpPenalty (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.critsCount (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.directHits (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.deathCount (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.respawns (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.numDefended (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.shots (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.equipmentDamageAssisted (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared._VehicleInfo.stunNum (Runtime property descriptor)
- gui.battle_results.reusable.shared - **IMPORTS** -> dossiers2.ui.layouts (Runtime module namespace reference)
- gui.battle_results.reusable.shared - **IMPORTS** -> gui.shared.gui_items.Vehicle (Runtime module namespace reference)
- gui.battle_results.reusable.shared - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.battle_results.reusable.shared.FairplayViolationsInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.shared.FairplayViolationsInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.shared.FairplayViolationsInfo.hasViolations (Runtime class dictionary)
- gui.battle_results.reusable.shared.FairplayViolationsInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.shared.FairplayViolationsInfo.getViolationName (Runtime class dictionary)
- gui.battle_results.reusable.shared.FairplayViolationsInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.shared.FairplayViolationsInfo.hasPenalties (Runtime class dictionary)
- gui.battle_results.reusable.shared.FairplayViolationsInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.shared.FairplayViolationsInfo.getPenaltyName (Runtime class dictionary)
- gui.battle_results.reusable.shared.FairplayViolationsInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.shared.FairplayViolationsInfo.getPenaltyDetails (Runtime class dictionary)
- gui.battle_results.reusable.shared.FairplayViolationsInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.shared.FairplayViolationsInfo.hasWarnings (Runtime class dictionary)
- gui.battle_results.reusable.shared.FairplayViolationsInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.shared.FairplayViolationsInfo.getWarningName (Runtime class dictionary)
- gui.battle_results.reusable.shared - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **INHERITS** -> gui.battle_results.reusable.shared._VehicleInfo (Runtime class __bases__)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.damageAssistedTrack (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.xpPenalty (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.sniperDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.damageAssistedRadio (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.rickochetsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.stunDuration (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.damageBlockedByArmor (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.xp (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.rollouts (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.explosionHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.numRecovered (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.makeForEnemy (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.isTeamKiller (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.vehicle (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.xpOther (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.achievementsIDs (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.numDestroyed (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.kills (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.numCaptured (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.makeForVehicle (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.noDamageDirectHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.equipmentDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.xpForAttack (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.tkills (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.haveInteractionDetails (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.xpForAssist (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.critsCount (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.deathCount (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.numDefended (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.directHits (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.spotted (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.killerID (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.piercingsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.piercingEnemyHits (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.piercings (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.droppedCapturePoints (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.critsInfo (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.damageAssisted (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.destructiblesDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.directHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.capturePoints (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.directEnemyHits (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.isKilledByTeamKiller (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.achievedLevel (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.respawns (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.mileage (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.shots (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.damaged (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.tdamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.shared.VehicleDetailedInfo._setSharedRecords (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.artilleryFortEquipDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.targetKills (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.damageAssistedStun (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.damageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.explosionHits (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.stunNum (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleDetailedInfo.equipmentDamageAssisted (Runtime property descriptor)
- gui.battle_results.reusable.shared.ItemInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.shared.ItemInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.ItemInfo.wasInBattle (Runtime property descriptor)
- gui.battle_results.reusable.shared.CRIT_MASK_SUB_TYPES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_results.reusable.shared.TeamBasesInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.shared.TeamBasesInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.TeamBasesInfo.capturePoints (Runtime property descriptor)
- gui.battle_results.reusable.shared.TeamBasesInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.TeamBasesInfo.droppedCapturePoints (Runtime property descriptor)
- gui.battle_results.reusable.shared - **IMPORTS** -> gui.battle_results.reusable.sort_keys (Runtime module namespace reference)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **INHERITS** -> gui.battle_results.reusable.shared._VehicleInfo (Runtime class __bases__)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.damageAssistedTrack (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.xpPenalty (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.addAvatarInfo (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.sniperDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.damageAssistedRadio (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.rickochetsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.stunDuration (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.getAchievements (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.xp (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo._accumulate (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.rollouts (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.explosionHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.numRecovered (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.achievementsIDs (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.vehicle (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.xpOther (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.addVehicleInfo (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.targetKills (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo._findFirstNoZero (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.numDestroyed (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.kills (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.numCaptured (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.noDamageDirectHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.equipmentDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.xpForAttack (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.tkills (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.damageAssistedStun (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.avatar (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.critsCount (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo._findMaxInt (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.numDefended (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.stunNum (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.spotted (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.killerID (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.damageBlockedByArmor (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.piercingsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.piercingEnemyHits (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.piercings (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.droppedCapturePoints (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.damageAssisted (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.directHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo._getAtrributeGenerator (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.deathReason (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.capturePoints (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.directEnemyHits (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.critsInfo (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.isKilledByTeamKiller (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.respawns (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.mileage (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.shots (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo._collectToDict (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.deathCount (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.damaged (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.tdamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.artilleryFortEquipDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.isTeamKiller (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.getVehiclesIterator (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.xpForAssist (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.vehicles (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.damageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.destructiblesDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo._collectToSet (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.explosionHits (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.directHits (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.shared.VehicleSummarizeInfo.equipmentDamageAssisted (Runtime property descriptor)
- gui.battle_results.reusable.shared.UnpackedInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.shared.UnpackedInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.shared.UnpackedInfo.getNumberOfUnpackedItems (Runtime class dictionary)
- gui.battle_results.reusable.shared.UnpackedInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.shared.UnpackedInfo.hasUnpackedItems (Runtime class dictionary)
- gui.battle_results.reusable.shared.UnpackedInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.shared.UnpackedInfo._addUnpackedItemID (Runtime class dictionary)