# renewable_subscription_common.passive_xp

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/renewable_subscription_common.passive_xp
- **Objects:** 105
- **Updated:** 2026-12-02 11:22:33

## Objects

### renewable_subscription_common.passive_xp

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/renewable_subscription_common/passive_xp.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CrewSlotValidationResult", 
    "CrewValidator", 
    "FORBIDDEN_TAGS", 
    "TankmanDescr", 
    "VEHICLE_CLASS_TAGS", 
    "VEHICLE_NO_CREW_TRANSFER_PENALTY_TAG", 
    "ValidationResult", 
    "_Tank", 
    "absolute_import", 
    "isTagsSetOk", 
    "tankmen", 
    "typing", 
    "vehicles"
  ]
}

### renewable_subscription_common.passive_xp.CrewSlotValidationResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Security and Validation

### renewable_subscription_common.passive_xp.CrewValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_isTankmanOk", 
    "validateCrew", 
    "validateCrewSlot"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills

### renewable_subscription_common.passive_xp.CrewValidator._isTankmanOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.CrewValidator"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.CrewValidator.validateCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.CrewValidator"
}

**Additional Topics:** Crew and Skills, Security and Validation

### renewable_subscription_common.passive_xp.CrewValidator.validateCrewSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.CrewValidator"
}

**Additional Topics:** Crew and Skills, Security and Validation

### renewable_subscription_common.passive_xp.TankmanDescr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 93, 
  "attribute_names": [
    "_TankmanDescr__findAffordableLevel", 
    "_TankmanDescr__initBonusSkillLevels", 
    "_TankmanDescr__initFromCompactDescr", 
    "_TankmanDescr__levelUpLastSkill", 
    "_TankmanDescr__paramsOnVehicle", 
    "_TankmanDescr__readSkills", 
    "_updateRank", 
    "addSkill", 
    "addXP", 
    "bonusSkills", 
    "bonusSkillsLevels", 
    "checkCrewRestrictionsByVehicleTags", 
    "checkRestrictionsByVehicleTags", 
    "checkSkillsRestrictionsByVehicleTags", 
    "dropIrrelevantSkills", 
    "dropSkill", 
    "dropSkills", 
    "earnedSkills", 
    "earnedSkillsCount", 
    "freeSkills", 
    "freeXP", 
    "getActiveBonusSkills", 
    "getActiveSkills", 
    "getActiveSkillsMask", 
    "getBattleXpGainFactor", 
    "getBonusSkillsForRole", 
    "getFullSkillsCount", 
    "getNewBonusSkillsCount", 
    "getNewSkillsCount", 
    "getPassport", 
    "getPossibleBonusSkills", 
    "getResidualXpForNextSkillLevel", 
    "getRestrictions", 
    "getRoleBonusSkills", 
    "getSkillLevelFromXp", 
    "getSkillsCountFromXp", 
    "getSkillsMask", 
    "getTotalSkillsProgress", 
    "getTotalSkillsProgressPercent", 
    "getXpCostForSkillsLevels", 
    "gid", 
    "group", 
    "hasMaxEfficiency", 
    "hasSkills", 
    "irrelevantSkills", 
    "isFreeDropSkills", 
    "isFreeSkillCompletionRequiped", 
    "isMaxSkillXp", 
    "isMaxedXp", 
    "isOwnVehicleOrPremium", 
    "isRestorable", 
    "isUnique", 
    "kpi", 
    "lastSkillLevel", 
    "lastSkillNumber", 
    "lastSkillSeqNumber", 
    "levelUpXpCost", 
    "makeCompactDescr", 
    "maxSkillsCount", 
    "nativeRoles", 
    "needEfficiencyXP", 
    "needXpForMaxSkills", 
    "needXpForVeteran", 
    "newFreeSkillsCount", 
    "replaceFreeSkill", 
    "replacePassport", 
    "respecialize", 
    "roleID", 
    "roleLevel", 
    "selectedBonusSkillsCount", 
    "selectedFreeSkills", 
    "selectedFreeSkillsCount", 
    "selectedSkills", 
    "selectedSkillsCount", 
    "skillLevel", 
    "skillLevels", 
    "skillUpXpCost", 
    "skills", 
    "skillsEfficiency", 
    "totalBonusSkills", 
    "totalMajorSkills", 
    "totalXP", 
    "truncateXP", 
    "validatePassport", 
    "validateSkill", 
    "validateSkillEquipment", 
    "validateSkillUtilization", 
    "vehicleTypeCompDescr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr._TankmanDescr__findAffordableLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentLevel, skillNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr._TankmanDescr__initBonusSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr._TankmanDescr__initFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, battleOnly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr._TankmanDescr__levelUpLastSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr._TankmanDescr__paramsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr._TankmanDescr__readSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cd, numSkills)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr._updateRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.addSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.addXP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.bonusSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.bonusSkillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.checkCrewRestrictionsByVehicleTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles, Crew and Skills

### renewable_subscription_common.passive_xp.TankmanDescr.checkRestrictionsByVehicleTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, restrictionType, errorMessage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.checkSkillsRestrictionsByVehicleTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles, Crew and Skills

### renewable_subscription_common.passive_xp.TankmanDescr.dropIrrelevantSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.dropSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.dropSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.earnedSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.earnedSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.freeSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.freeXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.getActiveBonusSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.getActiveSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.getActiveSkillsMask

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.getBattleXpGainFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType, commanderTutorXpBonusFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Battle Logic, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.getBonusSkillsForRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.getFullSkillsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.getNewBonusSkillsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.getNewSkillsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.getPassport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.getPossibleBonusSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.getResidualXpForNextSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.getRoleBonusSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, activeRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.getSkillLevelFromXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (skillsNum, availableXp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.getSkillsCountFromXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (availableXp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.getSkillsMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.getTotalSkillsProgress

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.getTotalSkillsProgressPercent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.getXpCostForSkillsLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (lastSkillLevel, lastSkillSeqNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.gid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.group

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.hasMaxEfficiency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.hasSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.irrelevantSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.isFreeDropSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.isFreeSkillCompletionRequiped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curUtilization)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.isMaxSkillXp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.isMaxedXp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.isOwnVehicleOrPremium

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles, Store and Purchases

### renewable_subscription_common.passive_xp.TankmanDescr.isRestorable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.kpi

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.lastSkillLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.lastSkillNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.lastSkillSeqNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.levelUpXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (fromSkillLevel, skillSeqNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.makeCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.maxSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.nativeRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.needEfficiencyXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.needXpForMaxSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.needXpForVeteran

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.newFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.replaceFreeSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldSkillName, newSkillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.replacePassport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.respecialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newVehicleTypeID, newSkillsEfficiency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.roleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.roleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.selectedBonusSkillsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.selectedFreeSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.selectedFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.selectedSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.selectedSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.skillLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.skillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, activeRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.skillUpXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (lastSkillSeqNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.skills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.skillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.totalBonusSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.totalMajorSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.totalXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.truncateXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.validatePassport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, isFemale, fnGroupID, firstNameID, lnGroupID, lastNameID, iGroupID, iconID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Security and Validation, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.validateSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Security and Validation, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.validateSkillEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr, idxInCrew, equipment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Security and Validation, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.validateSkillUtilization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Security and Validation, Vehicles

### renewable_subscription_common.passive_xp.TankmanDescr.vehicleTypeCompDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.VEHICLE_NO_CREW_TRANSFER_PENALTY_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

noCrewTransferPenalty

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp.ValidationResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ERRORS", 
    "appendError"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Security and Validation

### renewable_subscription_common.passive_xp.ValidationResult.ERRORS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.ValidationResult"
}

**Additional Topics:** Security and Validation

### renewable_subscription_common.passive_xp.ValidationResult.appendError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, error)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp.ValidationResult"
}

**Additional Topics:** Security and Validation

### renewable_subscription_common.passive_xp._Tank

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "hasNoCrewTransferPenalty", 
    "isPremium", 
    "isSameClass", 
    "nation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp._Tank.hasNoCrewTransferPenalty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp._Tank"
}

**Additional Topics:** Crew and Skills, Vehicles

### renewable_subscription_common.passive_xp._Tank.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp._Tank"
}

**Additional Topics:** Store and Purchases, Vehicles

### renewable_subscription_common.passive_xp._Tank.isSameClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.passive_xp._Tank"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp._Tank.nation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp._Tank"
}

**Additional Topics:** Vehicles

### renewable_subscription_common.passive_xp.isTagsSetOk

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- renewable_subscription_common.passive_xp - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- renewable_subscription_common.passive_xp.TankmanDescr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.isRestorable (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.lastSkillNumber (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.roleID (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.skillUpXpCost (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.getActiveSkills (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.skillLevel (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.isUnique (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.hasMaxEfficiency (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.replaceFreeSkill (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.nativeRoles (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.addSkill (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.replacePassport (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.getTotalSkillsProgress (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.getFullSkillsCount (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.irrelevantSkills (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr._TankmanDescr__initFromCompactDescr (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.dropIrrelevantSkills (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.group (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.needXpForMaxSkills (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.getPossibleBonusSkills (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.validateSkillUtilization (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.addXP (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.getRestrictions (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.lastSkillLevel (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.getRoleBonusSkills (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.getXpCostForSkillsLevels (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.isMaxSkillXp (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.freeXP (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.getBattleXpGainFactor (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.needEfficiencyXP (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.totalXP (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr._TankmanDescr__initBonusSkillLevels (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr._TankmanDescr__levelUpLastSkill (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.getBonusSkillsForRole (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.maxSkillsCount (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.freeSkills (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.selectedSkills (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.validatePassport (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.earnedSkillsCount (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.dropSkill (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.isFreeSkillCompletionRequiped (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.skills (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr._updateRank (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.getSkillLevelFromXp (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.checkSkillsRestrictionsByVehicleTags (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.kpi (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.isOwnVehicleOrPremium (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.roleLevel (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.getResidualXpForNextSkillLevel (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.selectedSkillsCount (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.needXpForVeteran (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.vehicleTypeCompDescr (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.validateSkillEquipment (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.hasSkills (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.isFreeDropSkills (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.checkRestrictionsByVehicleTags (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.bonusSkillsLevels (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.getTotalSkillsProgressPercent (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.getActiveSkillsMask (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.skillLevels (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.getSkillsMask (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.getSkillsCountFromXp (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.totalMajorSkills (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.getActiveBonusSkills (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.newFreeSkillsCount (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.selectedFreeSkillsCount (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.dropSkills (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.selectedBonusSkillsCount (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.truncateXP (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.isMaxedXp (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.getNewBonusSkillsCount (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.selectedFreeSkills (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr._TankmanDescr__findAffordableLevel (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.levelUpXpCost (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.bonusSkills (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.skillsEfficiency (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.respecialize (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.validateSkill (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr._TankmanDescr__readSkills (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.totalBonusSkills (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.checkCrewRestrictionsByVehicleTags (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.lastSkillSeqNumber (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.gid (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.makeCompactDescr (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.getPassport (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp.TankmanDescr.earnedSkills (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr.getNewSkillsCount (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.TankmanDescr._TankmanDescr__paramsOnVehicle (Runtime class dictionary)
- renewable_subscription_common.passive_xp.ValidationResult - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- renewable_subscription_common.passive_xp.ValidationResult - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.ValidationResult.appendError (Runtime class dictionary)
- renewable_subscription_common.passive_xp.ValidationResult - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.ValidationResult.ERRORS (Runtime class dictionary)
- renewable_subscription_common.passive_xp._Tank - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- renewable_subscription_common.passive_xp._Tank - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp._Tank.isPremium (Runtime property descriptor)
- renewable_subscription_common.passive_xp._Tank - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp._Tank.hasNoCrewTransferPenalty (Runtime property descriptor)
- renewable_subscription_common.passive_xp._Tank - **DECLARES_PROPERTY** -> renewable_subscription_common.passive_xp._Tank.nation (Runtime property descriptor)
- renewable_subscription_common.passive_xp._Tank - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp._Tank.isSameClass (Runtime class dictionary)
- renewable_subscription_common.passive_xp - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- renewable_subscription_common.passive_xp.CrewValidator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- renewable_subscription_common.passive_xp.CrewValidator - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.CrewValidator._isTankmanOk (Runtime class dictionary)
- renewable_subscription_common.passive_xp.CrewValidator - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.CrewValidator.validateCrewSlot (Runtime class dictionary)
- renewable_subscription_common.passive_xp.CrewValidator - **DECLARES_METHOD** -> renewable_subscription_common.passive_xp.CrewValidator.validateCrew (Runtime class dictionary)
- renewable_subscription_common.passive_xp - **IMPORTS** -> typing (Runtime module namespace reference)
- renewable_subscription_common.passive_xp.CrewSlotValidationResult - **INHERITS** -> __builtin__.object (Runtime class __bases__)