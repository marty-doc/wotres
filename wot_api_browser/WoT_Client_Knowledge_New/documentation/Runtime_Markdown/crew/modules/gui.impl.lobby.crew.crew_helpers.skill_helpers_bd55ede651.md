# gui.impl.lobby.crew.crew_helpers.skill_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.impl.lobby.crew.crew_helpers.skill_helpers
- **Objects:** 143
- **Updated:** 2026-12-02 11:11:24

## Objects

### gui.impl.lobby.crew.crew_helpers.skill_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/crew_helpers/skill_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "COMMON_SKILLS", 
    "CrewConstants", 
    "EMPTY_STRING", 
    "MAX_SKILLS_EFFICIENCY", 
    "MAX_SKILLS_EFFICIENCY_XP", 
    "MAX_SKILL_LEVEL", 
    "NPS", 
    "ROLES_BY_SKILLS", 
    "SKILLS_BY_ROLES", 
    "SkillLvlFormatter", 
    "Tankman", 
    "Tuple", 
    "copy", 
    "formatDescription", 
    "g_skillPackers", 
    "generateCompactDescr", 
    "getMaxSkillsEffAndLikeOwnVehTman", 
    "getRoleBySkillName", 
    "getSkillDescrArgs", 
    "getSkillDescription", 
    "getSkillParams", 
    "getSkillsLevelsForXp", 
    "getTmanNewSkillCount", 
    "getTmanWithSkill", 
    "getVehicleWithSkilledTman", 
    "isTankmanSkillIrrelevant", 
    "packBase", 
    "perks_constants", 
    "quickEarnCrewSkills", 
    "quickEarnTmanSkills", 
    "sortCrew", 
    "tankmen"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.CrewConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DONT_SHOW_LEVEL", 
    "MAX_BONUS_SKILLS_AMOUNT", 
    "MAX_FULL_SKILLS_FOR_DISCOUNT", 
    "MAX_MAJOR_SKILLS_AMOUNT", 
    "NEW_SKILL", 
    "NO_TANKMAN", 
    "SKILL_EFFICIENCY_MAX_LEVEL", 
    "SKILL_EFFICIENCY_UNTRAINED", 
    "SKILL_MAX_LEVEL", 
    "SKILL_MIN_LEVEL", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.CrewConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.CrewConstants"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.EMPTY_STRING

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.MAX_SKILLS_EFFICIENCY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.MAX_SKILLS_EFFICIENCY_XP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.MAX_SKILL_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.NPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BONUS_SKILL_ENABLING_FREQUENCY", 
    "MAX_BONUS_SKILLS_PER_ROLE", 
    "MAX_MAJOR_PERKS"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "MAX_FRACTION", 
    "MIN_FRACTION", 
    "NDIG", 
    "_SkillLvlFormatter__lvlCost", 
    "_SkillLvlFormatter__residual", 
    "_SkillLvlFormatter__skillLvl", 
    "_cmp", 
    "formatLvl", 
    "formattedSkillLvl", 
    "intSkillLvl", 
    "isSkillLvl", 
    "lvlCostXp", 
    "makeRealLvl", 
    "realSkillLvl", 
    "residualXp", 
    "roundLvl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.formatLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.formattedSkillLvl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.intSkillLvl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.isSkillLvl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.lvlCostXp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.makeRealLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.realSkillLvl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.residualXp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.roundLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (realNumber, ndig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 136, 
  "attribute_names": [
    "NO_VEHICLE_INV_ID", 
    "ROLES", 
    "TANKMEN_ROLES_ORDER", 
    "_NON_COMMANDER_SKILLS", 
    "_Tankman__brotherhoodMarkedAsActive", 
    "_Tankman__descriptor", 
    "_Tankman__packSkill", 
    "_bonusSkills", 
    "_buildSkills", 
    "_buildSkillsMap", 
    "_combinedRoles", 
    "_comparator", 
    "_compare", 
    "_dismissedAt", 
    "_equippedSkinID", 
    "_invID", 
    "_isDismissed", 
    "_itemTypeID", 
    "_itemTypeName", 
    "_itemsCache", 
    "_nationID", 
    "_skills", 
    "_skillsMap", 
    "_skinID", 
    "_vehicleBonuses", 
    "_vehicleDescr", 
    "_vehicleInvID", 
    "_vehicleNativeDescr", 
    "_vehicleSlotIdx", 
    "allSkillsLearned", 
    "availableSkills", 
    "bigIconDynAccessorWithSkin", 
    "bonusRoles", 
    "bonusSkills", 
    "bonusSkillsCount", 
    "bonusSkillsCountByRole", 
    "bonusSkillsLevels", 
    "bonusSlotsLevels", 
    "brotherhoodIsActive", 
    "buildBonusSkills", 
    "canHaveBoosterBonus", 
    "canLearnSkills", 
    "canUseSkillsInCurrentVehicle", 
    "combinedRoles", 
    "crewLevelIncrease", 
    "currentVehicleSkillsEfficiency", 
    "descriptor", 
    "dismissedAt", 
    "earnedSkills", 
    "earnedSkillsCount", 
    "efficiencyRoleLevel", 
    "extensionLessIcon", 
    "extensionLessIconRank", 
    "firstUserName", 
    "freeSkills", 
    "freeSkillsCount", 
    "freeSkillsNames", 
    "fullUserName", 
    "getDescription", 
    "getExtensionLessIconWithSkin", 
    "getFullUserNameWithSkin", 
    "getKpi", 
    "getNextLevelXpCost", 
    "getNextSkillXpCost", 
    "getPossibleSkills", 
    "getPossibleSkillsByRole", 
    "getVehicle", 
    "hasLowEfficiencyOnCurrentVehicle", 
    "hasNewSkill", 
    "hasSkillToLearn", 
    "icon", 
    "iconRank", 
    "invID", 
    "isDismissed", 
    "isFemale", 
    "isInNativeTank", 
    "isInPremiumTank", 
    "isInSkin", 
    "isInTank", 
    "isLockedByVehicle", 
    "isMaxCurrentVehicleSkillsEfficiency", 
    "isMaxRoleEfficiency", 
    "isMaxRoleLevel", 
    "isMaxSkillEfficiency", 
    "isRestorable", 
    "isSearchableByName", 
    "isSearchableBySkinName", 
    "isUntrained", 
    "itemTypeID", 
    "itemTypeName", 
    "lastUserName", 
    "loreDescription", 
    "maxSkillsCount", 
    "nationID", 
    "nativeTankRealRoleLevel", 
    "newBonusSkillsCountByRole", 
    "newFreeSkillsCount", 
    "newSkillsCount", 
    "rankUserName", 
    "realRoleLevel", 
    "rebuildSkills", 
    "role", 
    "roleLevel", 
    "roleUserName", 
    "roles", 
    "rolesInNativeVehicle", 
    "selectedFreeSkillsCount", 
    "setBrotherhoodActivity", 
    "setCombinedRoles", 
    "skillAlreadyLearned", 
    "skillIsInProgress", 
    "skillRoles", 
    "skills", 
    "skillsCount", 
    "skillsEfficiency", 
    "skillsEfficiencyXP", 
    "skillsInProgress", 
    "skillsLevels", 
    "skillsMap", 
    "skin", 
    "skinID", 
    "updateBonusesFromVehicle", 
    "vehicleBonuses", 
    "vehicleDescr", 
    "vehicleInvID", 
    "vehicleNativeDescr", 
    "vehicleNativeType", 
    "vehicleSlotIdx"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.ROLES

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman._Tankman__packSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman._buildSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman._buildSkillsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman._equippedSkinID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.allSkillsLearned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.availableSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bigIconDynAccessorWithSkin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bonusRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bonusSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bonusSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bonusSkillsCountByRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bonusSkillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bonusSlotsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.brotherhoodIsActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.buildBonusSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.canHaveBoosterBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.canLearnSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.canUseSkillsInCurrentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.combinedRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.crewLevelIncrease

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.currentVehicleSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.descriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.dismissedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.earnedSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.earnedSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.efficiencyRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.extensionLessIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.extensionLessIconRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.firstUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.freeSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.freeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.freeSkillsNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.fullUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getExtensionLessIconWithSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getFullUserNameWithSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getKpi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getNextLevelXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getNextSkillXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getPossibleSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getPossibleSkillsByRole

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.hasLowEfficiencyOnCurrentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.hasNewSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.hasSkillToLearn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.iconRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isDismissed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isFemale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isInNativeTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isInPremiumTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isInSkin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isInTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isLockedByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isMaxCurrentVehicleSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isMaxRoleEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isMaxRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isMaxSkillEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isRestorable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isSearchableByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isSearchableBySkinName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isUntrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.lastUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.loreDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.maxSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.nativeTankRealRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.newBonusSkillsCountByRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.newFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.newSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.rankUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.realRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.rebuildSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.roleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.roleUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.roles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.rolesInNativeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.selectedFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.setBrotherhoodActivity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.setCombinedRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, combinedRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillAlreadyLearned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillIsInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillsEfficiencyXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillsInProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillsMap

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skinID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.updateBonusesFromVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.vehicleBonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.vehicleDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.vehicleInvID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.vehicleNativeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.vehicleNativeType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.vehicleSlotIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tuple

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tuple"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.formatDescription

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (description, params)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.generateCompactDescr

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.getMaxSkillsEffAndLikeOwnVehTman

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.getRoleBySkillName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillName, **__)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.getSkillDescrArgs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.getSkillDescription

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankman, skill, skillLevel, skillBooster, isCmpSkill, isFakeSkillLvl, isIrrelevant)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.getSkillParams

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.getSkillsLevelsForXp

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.getTmanNewSkillCount

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.getTmanWithSkill

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.getVehicleWithSkilledTman

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.isTankmanSkillIrrelevant

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankman, skill)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_helpers.packBase

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descrArgs, skillLevel, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.quickEarnCrewSkills

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crew, selectedTankmanID, personalXP, commonXP)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.quickEarnTmanSkills

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_helpers.sortCrew

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crewItems, crewRoles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.isSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.lvlCostXp (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.formattedSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.roundLvl (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.intSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter._cmp (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.formatLvl (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.realSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.makeRealLvl (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.residualXp (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers - **IMPORTS** -> copy (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers.skill_helpers - **IMPORTS** -> items.components.perks_constants (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isRestorable (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isInNativeTank (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.extensionLessIconRank (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.hasNewSkill (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.maxSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skin (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.combinedRoles (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.vehicleDescr (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.iconRank (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.firstUserName (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bonusSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.loreDescription (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isInSkin (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isLockedByVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.role (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.nationID (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.allSkillsLearned (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.itemTypeID (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getDescription (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skinID (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isSearchableBySkinName (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.freeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.lastUserName (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.extensionLessIcon (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.freeSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.earnedSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isUntrained (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.roles (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.vehicleSlotIdx (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillRoles (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isMaxRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.vehicleNativeType (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillsInProgress (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman._equippedSkinID (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.invID (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.roleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.buildBonusSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.itemTypeName (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getNextLevelXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isSearchableByName (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.ROLES (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.freeSkillsNames (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.availableSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.rankUserName (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.vehicleNativeDescr (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.setCombinedRoles (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isInTank (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillIsInProgress (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.dismissedAt (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillAlreadyLearned (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.descriptor (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getNextSkillXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.canLearnSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.newSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.newFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getKpi (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isDismissed (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman._buildSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman._Tankman__packSkill (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.brotherhoodIsActive (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bonusRoles (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.vehicleBonuses (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.crewLevelIncrease (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.vehicleInvID (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bonusSlotsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman._buildSkillsMap (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.hasSkillToLearn (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.rebuildSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.realRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.roleUserName (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isInPremiumTank (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.icon (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getPossibleSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bonusSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillsMap (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bonusSkillsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman._compare (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isFemale (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.fullUserName (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.earnedSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tuple - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.Tuple._gorg (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.CrewConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.CrewConstants - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_helpers.CrewConstants._initialize (Runtime class dictionary)