# web.web_client_api.shop.crew

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.shop.crew
- **Objects:** 255
- **Updated:** 2026-12-02 11:23:44

## Objects

### web.web_client_api.shop.crew

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/shop/crew.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "GUI_NATIONS", 
    "PredicateCondition", 
    "R", 
    "RequestCriteria", 
    "ShopCrewCriteria", 
    "TManGender", 
    "TManLocation", 
    "Tankman", 
    "TankmanDescr", 
    "VEHICLE_CLASS_NAME", 
    "VEHICLE_TYPES_ORDER_INDICES", 
    "_EMPTY_STR", 
    "_INVALID_VALUE", 
    "_NEWBIE", 
    "_NEW_SKILL", 
    "_ShopRecruit", 
    "_ShopTankman", 
    "_UNDEFINED", 
    "_iterNationGroups", 
    "_iterNationsConfigs", 
    "_makePassport", 
    "_recruit", 
    "absolute_import", 
    "backport", 
    "first", 
    "generateCompactDescr", 
    "getNationConfig", 
    "makeTankman", 
    "nations", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.PredicateCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester._CriteriaCondition"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.PredicateCondition.getIntCDProtector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.PredicateCondition"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.PredicateCondition.lookInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.PredicateCondition"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Crew and Skills, Equipment and Consumables, Resources and Configuration

### web.web_client_api.shop.crew.RequestCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "conditions", 
    "getConditions", 
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.crew.RequestCriteria.conditions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.RequestCriteria"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.crew.RequestCriteria.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.RequestCriteria"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.crew.RequestCriteria.getIntCDProtector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.RequestCriteria"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.crew.RequestCriteria.lookInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.RequestCriteria"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.crew.ShopCrewCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "PREMIUM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.ShopCrewCriteria.PREMIUM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.ShopCrewCriteria"
}

**Additional Topics:** Store and Purchases, Crew and Skills, Equipment and Consumables

### web.web_client_api.shop.crew.TManGender

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "FEMALE", 
    "MALE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "web.web_client_api.common._Enum"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.TManGender._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TManGender"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.TManLocation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BARRACKS", 
    "DEMOBILIZED", 
    "NEWBIES", 
    "TANKS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "web.web_client_api.common._Enum"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.TManLocation._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TManLocation"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.Tankman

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.ROLES

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman._Tankman__packSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman._buildSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman._buildSkillsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman._equippedSkinID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.allSkillsLearned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.availableSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.bigIconDynAccessorWithSkin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.bonusRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.bonusSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.bonusSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.bonusSkillsCountByRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.bonusSkillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.bonusSlotsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.brotherhoodIsActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.buildBonusSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.canHaveBoosterBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.canLearnSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.canUseSkillsInCurrentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.Tankman.combinedRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.crewLevelIncrease

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.currentVehicleSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.Tankman.descriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Python API and Object Model, Store and Purchases

### web.web_client_api.shop.crew.Tankman.dismissedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.earnedSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.earnedSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.efficiencyRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.extensionLessIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.extensionLessIconRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.firstUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.freeSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.freeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.freeSkillsNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.fullUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.getExtensionLessIconWithSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Store and Purchases

### web.web_client_api.shop.crew.Tankman.getFullUserNameWithSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.getKpi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.getNextLevelXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.getNextSkillXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.getPossibleSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.getPossibleSkillsByRole

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.Tankman.hasLowEfficiencyOnCurrentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.Tankman.hasNewSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.hasSkillToLearn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.iconRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.isDismissed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.isFemale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.isInNativeTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.isInPremiumTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Store and Purchases, Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.shop.crew.Tankman.isInSkin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.isInTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.isLockedByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.Tankman.isMaxCurrentVehicleSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.Tankman.isMaxRoleEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.isMaxRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.isMaxSkillEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.isRestorable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.isSearchableByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.isSearchableBySkinName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.isUntrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.lastUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.loreDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.maxSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.nativeTankRealRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.newBonusSkillsCountByRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.newFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.newSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.rankUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.realRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.rebuildSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.roleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.roleUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.roles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.rolesInNativeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.Tankman.selectedFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.setBrotherhoodActivity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.setCombinedRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, combinedRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.skillAlreadyLearned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.skillIsInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.skillRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.skills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.skillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.skillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.skillsEfficiencyXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.skillsInProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.skillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.skillsMap

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.skin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.skinID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.Tankman.updateBonusesFromVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.Tankman.vehicleBonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.Tankman.vehicleDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Vehicles

### web.web_client_api.shop.crew.Tankman.vehicleInvID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.Tankman.vehicleNativeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.Tankman.vehicleNativeType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.Tankman.vehicleSlotIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.TankmanDescr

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr._TankmanDescr__findAffordableLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentLevel, skillNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr._TankmanDescr__initBonusSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr._TankmanDescr__initFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, battleOnly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr._TankmanDescr__levelUpLastSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr._TankmanDescr__paramsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.TankmanDescr._TankmanDescr__readSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cd, numSkills)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr._updateRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.addSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.addXP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.bonusSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.bonusSkillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.checkCrewRestrictionsByVehicleTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.TankmanDescr.checkRestrictionsByVehicleTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, restrictionType, errorMessage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.TankmanDescr.checkSkillsRestrictionsByVehicleTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.TankmanDescr.dropIrrelevantSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.dropSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.dropSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.earnedSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.earnedSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.freeSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.freeXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.getActiveBonusSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.getActiveSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.getActiveSkillsMask

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.getBattleXpGainFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType, commanderTutorXpBonusFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.TankmanDescr.getBonusSkillsForRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.getFullSkillsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.getNewBonusSkillsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.getNewSkillsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.getPassport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.getPossibleBonusSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.getResidualXpForNextSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.getRoleBonusSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, activeRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.getSkillLevelFromXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (skillsNum, availableXp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.getSkillsCountFromXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (availableXp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.getSkillsMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.getTotalSkillsProgress

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.getTotalSkillsProgressPercent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.getXpCostForSkillsLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (lastSkillLevel, lastSkillSeqNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.gid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.group

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.hasMaxEfficiency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.hasSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.irrelevantSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.isFreeDropSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.isFreeSkillCompletionRequiped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curUtilization)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.isMaxSkillXp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.isMaxedXp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.isOwnVehicleOrPremium

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Store and Purchases, Vehicles, Crew and Skills, Equipment and Consumables

### web.web_client_api.shop.crew.TankmanDescr.isRestorable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.kpi

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.lastSkillLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.lastSkillNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.lastSkillSeqNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.levelUpXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (fromSkillLevel, skillSeqNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.makeCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.maxSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.nativeRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.needEfficiencyXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.needXpForMaxSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.needXpForVeteran

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.newFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.replaceFreeSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldSkillName, newSkillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.replacePassport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.respecialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newVehicleTypeID, newSkillsEfficiency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.roleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.roleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.selectedBonusSkillsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.selectedFreeSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.selectedFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.selectedSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.selectedSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.skillLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.skillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, activeRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.skillUpXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (lastSkillSeqNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.skills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.skillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.totalBonusSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.totalMajorSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.totalXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.truncateXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.TankmanDescr.validatePassport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, isFemale, fnGroupID, firstNameID, lnGroupID, lastNameID, iGroupID, iconID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Security and Validation, Store and Purchases

### web.web_client_api.shop.crew.TankmanDescr.validateSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Security and Validation, Store and Purchases

### web.web_client_api.shop.crew.TankmanDescr.validateSkillEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr, idxInCrew, equipment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Security and Validation, Store and Purchases

### web.web_client_api.shop.crew.TankmanDescr.validateSkillUtilization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Security and Validation, Store and Purchases

### web.web_client_api.shop.crew.TankmanDescr.vehicleTypeCompDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.VEHICLE_CLASS_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AT_SPG", 
    "HEAVY_TANK", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew._EMPTY_STR

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew._INVALID_VALUE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew._NEWBIE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

newbie

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew._NEW_SKILL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

new_skill

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew._ShopRecruit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ShopRecruit__R_CREW", 
    "_ShopRecruit__getNewbieStr", 
    "groupName", 
    "iconRank", 
    "iconRole", 
    "location", 
    "nationID", 
    "nationName", 
    "nationUserName", 
    "rankID", 
    "rankUserName", 
    "role", 
    "roleID", 
    "roleName", 
    "roleUserName", 
    "vehicleNativeDescr"
  ], 
  "bases": [
    "web.web_client_api.shop.crew._ShopTankman"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew._ShopRecruit._ShopRecruit__R_CREW

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

**Additional Topics:** XML and Game Configuration, Crew and Skills, Equipment and Consumables, Resources and Configuration

### web.web_client_api.shop.crew._ShopRecruit._ShopRecruit__getNewbieStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew._ShopRecruit.groupName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew._ShopRecruit.iconRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew._ShopRecruit.iconRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew._ShopRecruit.location

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew._ShopRecruit.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew._ShopRecruit.nationName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew._ShopRecruit.nationUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew._ShopRecruit.rankID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew._ShopRecruit.rankUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew._ShopRecruit.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew._ShopRecruit.roleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew._ShopRecruit.roleName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew._ShopRecruit.roleUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew._ShopRecruit.vehicleNativeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew._ShopTankman

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_getNationGroup", 
    "gender", 
    "groupName", 
    "isPremium", 
    "location", 
    "nationName", 
    "nationUserName", 
    "rankID", 
    "role", 
    "roleID", 
    "roleName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew._ShopTankman._getNationGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationID, isPremium, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.crew._ShopTankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew._ShopTankman.gender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopTankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew._ShopTankman.groupName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopTankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew._ShopTankman.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopTankman"
}

**Additional Topics:** Store and Purchases, Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.shop.crew._ShopTankman.location

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopTankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew._ShopTankman.nationName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopTankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew._ShopTankman.nationUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopTankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew._ShopTankman.rankID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopTankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew._ShopTankman.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopTankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew._ShopTankman.roleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopTankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew._ShopTankman.roleName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopTankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew._UNDEFINED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

undefined

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew._iterNationGroups

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (config, isPremium, groupName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew._iterNationsConfigs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Store and Purchases

### web.web_client_api.shop.crew._makePassport

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recruitInfo, nationGroup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew._recruit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recruitInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.generateCompactDescr

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.crew.getNationConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Store and Purchases

### web.web_client_api.shop.crew.makeTankman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crewItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.crew.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Store and Purchases

## Relationships

- web.web_client_api.shop.crew - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- web.web_client_api.shop.crew.RequestCriteria - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.crew.RequestCriteria - **DECLARES_METHOD** -> web.web_client_api.shop.crew.RequestCriteria.lookInInventory (Runtime class dictionary)
- web.web_client_api.shop.crew.RequestCriteria - **DECLARES_METHOD** -> web.web_client_api.shop.crew.RequestCriteria.getIntCDProtector (Runtime class dictionary)
- web.web_client_api.shop.crew.RequestCriteria - **DECLARES_METHOD** -> web.web_client_api.shop.crew.RequestCriteria.getConditions (Runtime class dictionary)
- web.web_client_api.shop.crew.RequestCriteria - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.RequestCriteria.conditions (Runtime property descriptor)
- web.web_client_api.shop.crew - **IMPORTS** -> nations (Runtime module namespace reference)
- web.web_client_api.shop.crew.Tankman - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.skillsCount (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.isRestorable (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.isInNativeTank (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.extensionLessIconRank (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.hasNewSkill (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.maxSkillsCount (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.getVehicle (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.skin (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.combinedRoles (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.vehicleDescr (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.iconRank (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.firstUserName (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.bonusSkillsCount (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.loreDescription (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.isInSkin (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.isLockedByVehicle (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.role (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.nationID (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.allSkillsLearned (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.itemTypeID (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.getDescription (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.skinID (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.isSearchableBySkinName (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.freeSkillsCount (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.lastUserName (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.extensionLessIcon (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.freeSkills (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.skillsEfficiency (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.earnedSkillsCount (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.isUntrained (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.roles (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.vehicleSlotIdx (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.skillRoles (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.isMaxRoleLevel (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.vehicleNativeType (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.skills (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.skillsInProgress (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman._equippedSkinID (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.invID (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.roleLevel (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.buildBonusSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.itemTypeName (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.getNextLevelXpCost (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.isSearchableByName (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.ROLES (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.freeSkillsNames (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.availableSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.rankUserName (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.vehicleNativeDescr (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.skillsLevels (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.setCombinedRoles (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.isInTank (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.skillIsInProgress (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.dismissedAt (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.skillAlreadyLearned (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.descriptor (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.getNextSkillXpCost (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.canLearnSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.newSkillsCount (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.newFreeSkillsCount (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.getKpi (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.isDismissed (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman._buildSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman._Tankman__packSkill (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.brotherhoodIsActive (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.bonusRoles (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.vehicleBonuses (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.crewLevelIncrease (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.vehicleInvID (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.bonusSlotsLevels (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman._buildSkillsMap (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.hasSkillToLearn (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.rebuildSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.realRoleLevel (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.roleUserName (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.isInPremiumTank (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.icon (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.getPossibleSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.bonusSkills (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.skillsMap (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.bonusSkillsLevels (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman._compare (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.isFemale (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.fullUserName (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.Tankman.earnedSkills (Runtime property descriptor)
- web.web_client_api.shop.crew.TManLocation - **INHERITS** -> web.web_client_api.common._Enum (Runtime class __bases__)
- web.web_client_api.shop.crew.TManLocation - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TManLocation._member_type_ (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.isRestorable (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.lastSkillNumber (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.roleID (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.skillUpXpCost (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.getActiveSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.skillLevel (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.isUnique (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.hasMaxEfficiency (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.replaceFreeSkill (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.nativeRoles (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.addSkill (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.replacePassport (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.getTotalSkillsProgress (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.getFullSkillsCount (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.irrelevantSkills (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr._TankmanDescr__initFromCompactDescr (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.dropIrrelevantSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.group (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.needXpForMaxSkills (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.getPossibleBonusSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.validateSkillUtilization (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.addXP (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.getRestrictions (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.lastSkillLevel (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.getRoleBonusSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.getXpCostForSkillsLevels (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.isMaxSkillXp (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.freeXP (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.getBattleXpGainFactor (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.needEfficiencyXP (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.totalXP (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr._TankmanDescr__initBonusSkillLevels (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr._TankmanDescr__levelUpLastSkill (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.getBonusSkillsForRole (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.maxSkillsCount (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.freeSkills (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.selectedSkills (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.validatePassport (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.earnedSkillsCount (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.dropSkill (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.isFreeSkillCompletionRequiped (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.skills (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr._updateRank (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.getSkillLevelFromXp (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.checkSkillsRestrictionsByVehicleTags (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.kpi (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.isOwnVehicleOrPremium (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.roleLevel (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.getResidualXpForNextSkillLevel (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.selectedSkillsCount (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.needXpForVeteran (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.vehicleTypeCompDescr (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.validateSkillEquipment (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.hasSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.isFreeDropSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.checkRestrictionsByVehicleTags (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.bonusSkillsLevels (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.getTotalSkillsProgressPercent (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.getActiveSkillsMask (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.skillLevels (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.getSkillsMask (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.getSkillsCountFromXp (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.totalMajorSkills (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.getActiveBonusSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.newFreeSkillsCount (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.selectedFreeSkillsCount (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.dropSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.selectedBonusSkillsCount (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.truncateXP (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.isMaxedXp (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.getNewBonusSkillsCount (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.selectedFreeSkills (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr._TankmanDescr__findAffordableLevel (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.levelUpXpCost (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.bonusSkills (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.skillsEfficiency (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.respecialize (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.validateSkill (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr._TankmanDescr__readSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.totalBonusSkills (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.checkCrewRestrictionsByVehicleTags (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.lastSkillSeqNumber (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.gid (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.makeCompactDescr (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.getPassport (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew.TankmanDescr.earnedSkills (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr.getNewSkillsCount (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TankmanDescr._TankmanDescr__paramsOnVehicle (Runtime class dictionary)
- web.web_client_api.shop.crew._ShopRecruit - **INHERITS** -> web.web_client_api.shop.crew._ShopTankman (Runtime class __bases__)
- web.web_client_api.shop.crew._ShopRecruit - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew._ShopRecruit.rankID (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew._ShopRecruit.roleID (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew._ShopRecruit.nationName (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew._ShopRecruit.rankUserName (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew._ShopRecruit.roleUserName (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew._ShopRecruit.vehicleNativeDescr (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew._ShopRecruit.nationUserName (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit - **DECLARES_METHOD** -> web.web_client_api.shop.crew._ShopRecruit._ShopRecruit__getNewbieStr (Runtime class dictionary)
- web.web_client_api.shop.crew._ShopRecruit - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew._ShopRecruit.iconRank (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew._ShopRecruit.groupName (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew._ShopRecruit.role (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew._ShopRecruit.location (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew._ShopRecruit.iconRole (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew._ShopRecruit.roleName (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew._ShopRecruit.nationID (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit - **DECLARES_METHOD** -> web.web_client_api.shop.crew._ShopRecruit._ShopRecruit__R_CREW (Runtime class dictionary)
- web.web_client_api.shop.crew.PredicateCondition - **INHERITS** -> gui.shared.utils.requesters.ItemsRequester._CriteriaCondition (Runtime class __bases__)
- web.web_client_api.shop.crew.PredicateCondition - **DECLARES_METHOD** -> web.web_client_api.shop.crew.PredicateCondition.lookInInventory (Runtime class dictionary)
- web.web_client_api.shop.crew.PredicateCondition - **DECLARES_METHOD** -> web.web_client_api.shop.crew.PredicateCondition.getIntCDProtector (Runtime class dictionary)
- web.web_client_api.shop.crew.VEHICLE_CLASS_NAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.shop.crew - **IMPORTS** -> typing (Runtime module namespace reference)
- web.web_client_api.shop.crew._ShopTankman - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.crew._ShopTankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew._ShopTankman.isPremium (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopTankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew._ShopTankman.roleID (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopTankman - **DECLARES_METHOD** -> web.web_client_api.shop.crew._ShopTankman._getNationGroup (Runtime class dictionary)
- web.web_client_api.shop.crew._ShopTankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew._ShopTankman.rankID (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopTankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew._ShopTankman.gender (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopTankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew._ShopTankman.nationName (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopTankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew._ShopTankman.groupName (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopTankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew._ShopTankman.role (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopTankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew._ShopTankman.location (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopTankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew._ShopTankman.nationUserName (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopTankman - **DECLARES_PROPERTY** -> web.web_client_api.shop.crew._ShopTankman.roleName (Runtime property descriptor)
- web.web_client_api.shop.crew.ShopCrewCriteria - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.crew.ShopCrewCriteria - **DECLARES_METHOD** -> web.web_client_api.shop.crew.ShopCrewCriteria.PREMIUM (Runtime class dictionary)
- web.web_client_api.shop.crew.TManGender - **INHERITS** -> web.web_client_api.common._Enum (Runtime class __bases__)
- web.web_client_api.shop.crew.TManGender - **DECLARES_METHOD** -> web.web_client_api.shop.crew.TManGender._member_type_ (Runtime class dictionary)