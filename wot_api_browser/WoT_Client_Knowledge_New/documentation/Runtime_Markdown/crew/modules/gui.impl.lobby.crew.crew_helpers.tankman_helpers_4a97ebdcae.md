# gui.impl.lobby.crew.crew_helpers.tankman_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.impl.lobby.crew.crew_helpers.tankman_helpers
- **Objects:** 105
- **Updated:** 2026-12-02 11:11:25

## Objects

### gui.impl.lobby.crew.crew_helpers.tankman_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/crew_helpers/tankman_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "GRACE_PERIOD_RESET_PERK", 
    "IItemsCache", 
    "TankmanDescr", 
    "dependency", 
    "getBethsSlotsCount", 
    "getFinalRetrainCost", 
    "getPerksResetGracePeriod", 
    "getPriceDiscountMassRetrain", 
    "getRetrainCost", 
    "isPremiumRetrainWarning", 
    "time"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.GRACE_PERIOD_RESET_PERK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

grace_period_reset_perk

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._TankmanDescr__findAffordableLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentLevel, skillNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._TankmanDescr__initBonusSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._TankmanDescr__initFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, battleOnly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._TankmanDescr__levelUpLastSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._TankmanDescr__paramsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._TankmanDescr__readSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cd, numSkills)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._updateRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.addSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.addXP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.bonusSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.bonusSkillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.checkCrewRestrictionsByVehicleTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.checkRestrictionsByVehicleTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, restrictionType, errorMessage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.checkSkillsRestrictionsByVehicleTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.dropIrrelevantSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.dropSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.dropSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.earnedSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.earnedSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.freeSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.freeXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getActiveBonusSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getActiveSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getActiveSkillsMask

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getBattleXpGainFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType, commanderTutorXpBonusFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getBonusSkillsForRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getFullSkillsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getNewBonusSkillsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getNewSkillsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getPassport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getPossibleBonusSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getResidualXpForNextSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getRoleBonusSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, activeRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getSkillLevelFromXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (skillsNum, availableXp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getSkillsCountFromXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (availableXp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getSkillsMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getTotalSkillsProgress

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getTotalSkillsProgressPercent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getXpCostForSkillsLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (lastSkillLevel, lastSkillSeqNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.gid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.group

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.hasMaxEfficiency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.hasSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.irrelevantSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isFreeDropSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isFreeSkillCompletionRequiped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curUtilization)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isMaxSkillXp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isMaxedXp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isOwnVehicleOrPremium

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isRestorable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.kpi

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.lastSkillLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.lastSkillNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.lastSkillSeqNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.levelUpXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (fromSkillLevel, skillSeqNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.makeCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.maxSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.nativeRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.needEfficiencyXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.needXpForMaxSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.needXpForVeteran

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.newFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.replaceFreeSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldSkillName, newSkillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.replacePassport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.respecialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newVehicleTypeID, newSkillsEfficiency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.roleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.roleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.selectedBonusSkillsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.selectedFreeSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.selectedFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.selectedSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.selectedSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.skillLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.skillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, activeRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.skillUpXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (lastSkillSeqNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.skills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.skillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.totalBonusSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.totalMajorSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.totalXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.truncateXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.validatePassport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, isFemale, fnGroupID, firstNameID, lnGroupID, lastNameID, iGroupID, iconID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.validateSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.validateSkillEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr, idxInCrew, equipment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.validateSkillUtilization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.vehicleTypeCompDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.getBethsSlotsCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.getFinalRetrainCost

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tmanDescr, cost)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.getPerksResetGracePeriod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.getPriceDiscountMassRetrain

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.getRetrainCost

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankmanCost, opts)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.isPremiumRetrainWarning

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Store and Purchases

## Relationships

- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isRestorable (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.lastSkillNumber (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.roleID (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.skillUpXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getActiveSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.skillLevel (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isUnique (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.hasMaxEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.replaceFreeSkill (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.nativeRoles (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.addSkill (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.replacePassport (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getTotalSkillsProgress (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getFullSkillsCount (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.irrelevantSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._TankmanDescr__initFromCompactDescr (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.dropIrrelevantSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.group (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.needXpForMaxSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getPossibleBonusSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.validateSkillUtilization (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.addXP (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getRestrictions (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.lastSkillLevel (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getRoleBonusSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getXpCostForSkillsLevels (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isMaxSkillXp (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.freeXP (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getBattleXpGainFactor (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.needEfficiencyXP (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.totalXP (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._TankmanDescr__initBonusSkillLevels (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._TankmanDescr__levelUpLastSkill (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getBonusSkillsForRole (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.maxSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.freeSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.selectedSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.validatePassport (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.earnedSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.dropSkill (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isFreeSkillCompletionRequiped (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.skills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._updateRank (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getSkillLevelFromXp (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.checkSkillsRestrictionsByVehicleTags (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.kpi (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isOwnVehicleOrPremium (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.roleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getResidualXpForNextSkillLevel (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.selectedSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.needXpForVeteran (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.vehicleTypeCompDescr (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.validateSkillEquipment (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.hasSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isFreeDropSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.checkRestrictionsByVehicleTags (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.bonusSkillsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getTotalSkillsProgressPercent (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getActiveSkillsMask (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.skillLevels (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getSkillsMask (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getSkillsCountFromXp (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.totalMajorSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getActiveBonusSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.newFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.selectedFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.dropSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.selectedBonusSkillsCount (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.truncateXP (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isMaxedXp (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getNewBonusSkillsCount (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.selectedFreeSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._TankmanDescr__findAffordableLevel (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.levelUpXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.bonusSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.skillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.respecialize (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.validateSkill (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._TankmanDescr__readSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.totalBonusSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.checkCrewRestrictionsByVehicleTags (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.lastSkillSeqNumber (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.gid (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.makeCompactDescr (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getPassport (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.earnedSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getNewSkillsCount (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._TankmanDescr__paramsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers - **IMPORTS** -> time (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers - **IMPORTS** -> BigWorld (Runtime module namespace reference)