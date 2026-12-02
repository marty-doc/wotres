# gui.shared.utils.tankmen_stats_cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicles
- **Identifier:** REPL://module/gui.shared.utils.tankmen_stats_cache
- **Objects:** 150
- **Updated:** 2026-12-02 11:17:34

## Objects

### gui.shared.utils.tankmen_stats_cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/tankmen_stats_cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "LOCK_REASON", 
    "LOG_DEBUG_DEV", 
    "Tankman", 
    "TankmenStatsCache", 
    "_JunkComponent", 
    "_ResetFillComponent", 
    "_TankmanContext", 
    "absolute_import", 
    "crew_junk_convert_helper", 
    "dependency", 
    "vehicles", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.LOCK_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ANY_MASK", 
    "BREAKER", 
    "IN_QUEUE", 
    "NONE", 
    "ON_ARENA", 
    "PREBATTLE", 
    "UNIT"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.shared.utils.tankmen_stats_cache.Tankman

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.ROLES

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman._Tankman__packSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman._buildSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman._buildSkillsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman._equippedSkinID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.allSkillsLearned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.availableSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.bigIconDynAccessorWithSkin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.bonusRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.bonusSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.bonusSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.bonusSkillsCountByRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.bonusSkillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.bonusSlotsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.brotherhoodIsActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.buildBonusSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.canHaveBoosterBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.canLearnSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.canUseSkillsInCurrentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.combinedRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.crewLevelIncrease

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.currentVehicleSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.descriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.utils.tankmen_stats_cache.Tankman.dismissedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.earnedSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.earnedSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.efficiencyRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.extensionLessIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.extensionLessIconRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.firstUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.freeSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.freeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.freeSkillsNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.fullUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.getExtensionLessIconWithSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.utils.tankmen_stats_cache.Tankman.getFullUserNameWithSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.getKpi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.getNextLevelXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.getNextSkillXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.getPossibleSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.getPossibleSkillsByRole

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.hasLowEfficiencyOnCurrentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.hasNewSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.hasSkillToLearn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.iconRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.isDismissed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.isFemale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.isInNativeTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.isInPremiumTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.utils.tankmen_stats_cache.Tankman.isInSkin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.isInTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.isLockedByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.isMaxCurrentVehicleSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.isMaxRoleEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.isMaxRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.isMaxSkillEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.isRestorable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.isSearchableByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.isSearchableBySkinName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.isUntrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.lastUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.loreDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.maxSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.nativeTankRealRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.newBonusSkillsCountByRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.newFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.newSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.rankUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.realRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.rebuildSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.roleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.roleUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.roles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.rolesInNativeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.selectedFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.setBrotherhoodActivity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.setCombinedRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, combinedRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.skillAlreadyLearned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.skillIsInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.skillRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.skills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.skillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.skillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.skillsEfficiencyXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.skillsInProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.skillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.skillsMap

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.skin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.skinID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.updateBonusesFromVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.vehicleBonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.vehicleDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.vehicleInvID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.vehicleNativeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.vehicleNativeType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.Tankman.vehicleSlotIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.TankmenStatsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_reset", 
    "hasAnyTmanForFill", 
    "hasAnyTmanForReset", 
    "hasJunkTankman", 
    "itemsCache", 
    "setNeedUpdate", 
    "setResetFillEnabled", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.TankmenStatsCache._reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.TankmenStatsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.TankmenStatsCache.hasAnyTmanForFill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.TankmenStatsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.TankmenStatsCache.hasAnyTmanForReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.TankmenStatsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.TankmenStatsCache.hasJunkTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.TankmenStatsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.TankmenStatsCache.setNeedUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.TankmenStatsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.TankmenStatsCache.setResetFillEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.TankmenStatsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache.TankmenStatsCache.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.TankmenStatsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.tankmen_stats_cache._JunkComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "checkTankman", 
    "hasJunkTankman", 
    "isComplete", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.shared.utils.tankmen_stats_cache._JunkComponent.checkTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._JunkComponent"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.shared.utils.tankmen_stats_cache._JunkComponent.hasJunkTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._JunkComponent"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.shared.utils.tankmen_stats_cache._JunkComponent.isComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._JunkComponent"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.shared.utils.tankmen_stats_cache._JunkComponent.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._JunkComponent"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.shared.utils.tankmen_stats_cache._ResetFillComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_canFill", 
    "_canReset", 
    "checkTankman", 
    "hasAnyTmanForFill", 
    "hasAnyTmanForReset", 
    "isComplete", 
    "reset", 
    "setEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.shared.utils.tankmen_stats_cache._ResetFillComponent._canFill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tmanCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._ResetFillComponent"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.shared.utils.tankmen_stats_cache._ResetFillComponent._canReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tmanCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._ResetFillComponent"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.shared.utils.tankmen_stats_cache._ResetFillComponent.checkTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._ResetFillComponent"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.shared.utils.tankmen_stats_cache._ResetFillComponent.hasAnyTmanForFill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._ResetFillComponent"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.shared.utils.tankmen_stats_cache._ResetFillComponent.hasAnyTmanForReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._ResetFillComponent"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.shared.utils.tankmen_stats_cache._ResetFillComponent.isComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._ResetFillComponent"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.shared.utils.tankmen_stats_cache._ResetFillComponent.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._ResetFillComponent"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.shared.utils.tankmen_stats_cache._ResetFillComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._ResetFillComponent"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.shared.utils.tankmen_stats_cache._TankmanContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "NOT_INITIALIZED", 
    "_isVehicleLocked", 
    "canAddAnyBonusSkill", 
    "canAddAnyMajorSkill", 
    "isJunkTankman", 
    "isLockedByVehicle", 
    "isTrashTankman", 
    "vehicleData", 
    "vehicleType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.utils.tankmen_stats_cache._TankmanContext._isVehicleLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._TankmanContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.utils.tankmen_stats_cache._TankmanContext.canAddAnyBonusSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._TankmanContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.shared.utils.tankmen_stats_cache._TankmanContext.canAddAnyMajorSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._TankmanContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.shared.utils.tankmen_stats_cache._TankmanContext.isJunkTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._TankmanContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.utils.tankmen_stats_cache._TankmanContext.isLockedByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._TankmanContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.utils.tankmen_stats_cache._TankmanContext.isTrashTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._TankmanContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.utils.tankmen_stats_cache._TankmanContext.vehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._TankmanContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.utils.tankmen_stats_cache._TankmanContext.vehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._TankmanContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.utils.tankmen_stats_cache.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.shared.utils.tankmen_stats_cache._JunkComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.tankmen_stats_cache._JunkComponent - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache._JunkComponent.reset (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._JunkComponent - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache._JunkComponent.hasJunkTankman (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._JunkComponent - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache._JunkComponent.checkTankman (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._JunkComponent - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache._JunkComponent.isComplete (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._TankmanContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.tankmen_stats_cache._TankmanContext - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache._TankmanContext.vehicleData (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._TankmanContext - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache._TankmanContext.canAddAnyMajorSkill (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._TankmanContext - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache._TankmanContext.canAddAnyBonusSkill (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._TankmanContext - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache._TankmanContext.vehicleType (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._TankmanContext - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache._TankmanContext.isLockedByVehicle (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._TankmanContext - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache._TankmanContext.isJunkTankman (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._TankmanContext - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache._TankmanContext.isTrashTankman (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._TankmanContext - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache._TankmanContext._isVehicleLocked (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.utils.tankmen_stats_cache - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.shared.utils.tankmen_stats_cache - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.utils.tankmen_stats_cache.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.tankmen_stats_cache.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.IItemsCache.items (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.IItemsCache - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.IItemsCache.update (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.IItemsCache - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.IItemsCache.fini (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.IItemsCache - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.IItemsCache.init (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.IItemsCache - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache - **IMPORTS** -> items.crew_junk_convert_helper (Runtime module namespace reference)
- gui.shared.utils.tankmen_stats_cache._ResetFillComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.tankmen_stats_cache._ResetFillComponent - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache._ResetFillComponent.reset (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._ResetFillComponent - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache._ResetFillComponent.setEnabled (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._ResetFillComponent - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache._ResetFillComponent.checkTankman (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._ResetFillComponent - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache._ResetFillComponent._canFill (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._ResetFillComponent - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache._ResetFillComponent.isComplete (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._ResetFillComponent - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache._ResetFillComponent._canReset (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._ResetFillComponent - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache._ResetFillComponent.hasAnyTmanForReset (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._ResetFillComponent - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache._ResetFillComponent.hasAnyTmanForFill (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.skillsCount (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.isRestorable (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.isInNativeTank (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.extensionLessIconRank (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.hasNewSkill (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.maxSkillsCount (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.getVehicle (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.skin (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.combinedRoles (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.vehicleDescr (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.iconRank (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.firstUserName (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.bonusSkillsCount (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.loreDescription (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.isInSkin (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.isLockedByVehicle (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.role (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.nationID (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.allSkillsLearned (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.itemTypeID (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.getDescription (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.skinID (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.isSearchableBySkinName (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.freeSkillsCount (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.lastUserName (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.extensionLessIcon (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.freeSkills (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.skillsEfficiency (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.earnedSkillsCount (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.isUntrained (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.roles (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.vehicleSlotIdx (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.skillRoles (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.isMaxRoleLevel (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.vehicleNativeType (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.skills (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.skillsInProgress (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman._equippedSkinID (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.invID (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.roleLevel (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.buildBonusSkills (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.itemTypeName (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.getNextLevelXpCost (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.isSearchableByName (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.ROLES (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.freeSkillsNames (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.availableSkills (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.rankUserName (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.vehicleNativeDescr (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.skillsLevels (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.setCombinedRoles (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.isInTank (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.skillIsInProgress (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.dismissedAt (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.skillAlreadyLearned (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.descriptor (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.getNextSkillXpCost (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.canLearnSkills (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.newSkillsCount (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.newFreeSkillsCount (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.getKpi (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.isDismissed (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman._buildSkills (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman._Tankman__packSkill (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.brotherhoodIsActive (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.bonusRoles (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.vehicleBonuses (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.crewLevelIncrease (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.vehicleInvID (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.bonusSlotsLevels (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman._buildSkillsMap (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.hasSkillToLearn (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.rebuildSkills (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.realRoleLevel (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.roleUserName (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.isInPremiumTank (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.icon (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.getPossibleSkills (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.bonusSkills (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.skillsMap (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.bonusSkillsLevels (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman._compare (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.isFemale (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.fullUserName (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman - **DECLARES_PROPERTY** -> gui.shared.utils.tankmen_stats_cache.Tankman.earnedSkills (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.TankmenStatsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.tankmen_stats_cache.TankmenStatsCache - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.TankmenStatsCache.hasJunkTankman (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.TankmenStatsCache - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.TankmenStatsCache.setNeedUpdate (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.TankmenStatsCache - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.TankmenStatsCache.setResetFillEnabled (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.TankmenStatsCache - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.TankmenStatsCache.update (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.TankmenStatsCache - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.TankmenStatsCache.hasAnyTmanForReset (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.TankmenStatsCache - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.TankmenStatsCache.hasAnyTmanForFill (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.TankmenStatsCache - **DECLARES_METHOD** -> gui.shared.utils.tankmen_stats_cache.TankmenStatsCache._reset (Runtime class dictionary)