# gui.impl.lobby.crew.crew_helpers.skill_model_setup

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.impl.lobby.crew.crew_helpers.skill_model_setup
- **Objects:** 144
- **Updated:** 2026-12-02 11:11:25

## Objects

### gui.impl.lobby.crew.crew_helpers.skill_model_setup

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/crew_helpers/skill_model_setup.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BattleBooster", 
    "CONST_CONTAINER", 
    "IItemsCache", 
    "ModelProps", 
    "SkillModel", 
    "Tankman", 
    "defaultPropsGetters", 
    "dependency", 
    "getBattleBooster", 
    "getIsIrrelevant", 
    "getIsZero", 
    "getModelBattleBooster", 
    "getRoleName", 
    "getSkillIconName", 
    "getSkillLevel", 
    "getSkillName", 
    "isSkillLearnt", 
    "skillModelSetup", 
    "skillSimpleModelSetup", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.BattleBooster

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "IMPROVED", 
    "LEARNED", 
    "NONE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.BattleBooster._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.BattleBooster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.ModelProps

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BATTLE_BOOSTER", 
    "ICON_NAME", 
    "IS_IRRELEVANT", 
    "IS_ZERO", 
    "LEVEL", 
    "NAME", 
    "ROLE_NAME"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getBattleBooster", 
    "getIsIrrelevant", 
    "getIsZero", 
    "setBattleBooster", 
    "setIsIrrelevant", 
    "setIsZero"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_simple_model.SkillSimpleModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel.getBattleBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel.getIsIrrelevant

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel.getIsZero

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel.setBattleBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel.setIsIrrelevant

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel.setIsZero

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.ROLES

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman._Tankman__packSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman._buildSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman._buildSkillsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman._equippedSkinID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.allSkillsLearned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.availableSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bigIconDynAccessorWithSkin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bonusRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bonusSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bonusSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bonusSkillsCountByRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bonusSkillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bonusSlotsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.brotherhoodIsActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.buildBonusSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.canHaveBoosterBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.canLearnSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.canUseSkillsInCurrentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.combinedRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.crewLevelIncrease

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.currentVehicleSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.descriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Python API and Object Model

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.dismissedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.earnedSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.earnedSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.efficiencyRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.extensionLessIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.extensionLessIconRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.firstUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.freeSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.freeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.freeSkillsNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.fullUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getExtensionLessIconWithSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getFullUserNameWithSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getKpi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getNextLevelXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getNextSkillXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getPossibleSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getPossibleSkillsByRole

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.hasLowEfficiencyOnCurrentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.hasNewSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.hasSkillToLearn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.iconRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isDismissed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isFemale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isInNativeTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isInPremiumTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isInSkin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isInTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isLockedByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isMaxCurrentVehicleSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isMaxRoleEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isMaxRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isMaxSkillEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isRestorable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isSearchableByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isSearchableBySkinName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isUntrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.lastUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.loreDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.maxSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.nativeTankRealRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.newBonusSkillsCountByRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.newFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.newSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.rankUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.realRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.rebuildSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.roleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.roleUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.roles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.rolesInNativeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.selectedFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.setBrotherhoodActivity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.setCombinedRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, combinedRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillAlreadyLearned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillIsInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillsEfficiencyXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillsInProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillsMap

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skinID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.updateBonusesFromVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.vehicleBonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.vehicleDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.vehicleInvID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.vehicleNativeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.vehicleNativeType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.vehicleSlotIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.getBattleBooster

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, skillName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.getIsIrrelevant

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skill, **__)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.getIsZero

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.getModelBattleBooster

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.getRoleName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.getSkillIconName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.getSkillLevel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.getSkillName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.isSkillLearnt

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillName, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.skillModelSetup

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.skillSimpleModelSetup

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.BattleBooster - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.BattleBooster - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.BattleBooster._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isRestorable (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isInNativeTank (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.extensionLessIconRank (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.hasNewSkill (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.maxSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skin (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.combinedRoles (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.vehicleDescr (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.iconRank (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.firstUserName (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bonusSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.loreDescription (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isInSkin (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isLockedByVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.role (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.nationID (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.allSkillsLearned (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.itemTypeID (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getDescription (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skinID (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isSearchableBySkinName (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.freeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.lastUserName (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.extensionLessIcon (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.freeSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.earnedSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isUntrained (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.roles (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.vehicleSlotIdx (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillRoles (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isMaxRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.vehicleNativeType (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillsInProgress (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman._equippedSkinID (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.invID (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.roleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.buildBonusSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.itemTypeName (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getNextLevelXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isSearchableByName (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.ROLES (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.freeSkillsNames (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.availableSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.rankUserName (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.vehicleNativeDescr (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.setCombinedRoles (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isInTank (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillIsInProgress (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.dismissedAt (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillAlreadyLearned (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.descriptor (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getNextSkillXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.canLearnSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.newSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.newFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getKpi (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isDismissed (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman._buildSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman._Tankman__packSkill (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.brotherhoodIsActive (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bonusRoles (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.vehicleBonuses (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.crewLevelIncrease (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.vehicleInvID (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bonusSlotsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman._buildSkillsMap (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.hasSkillToLearn (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.rebuildSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.realRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.roleUserName (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isInPremiumTank (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.icon (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getPossibleSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bonusSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillsMap (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bonusSkillsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman._compare (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isFemale (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.fullUserName (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.earnedSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_simple_model.SkillSimpleModel (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel.setIsIrrelevant (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel.setBattleBooster (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel.getBattleBooster (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel.setIsZero (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel.getIsZero (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel.getIsIrrelevant (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.ModelProps - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)