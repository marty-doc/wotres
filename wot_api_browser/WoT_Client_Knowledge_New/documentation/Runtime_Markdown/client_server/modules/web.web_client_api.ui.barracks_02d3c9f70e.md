# web.web_client_api.ui.barracks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.ui.barracks
- **Objects:** 177
- **Updated:** 2026-12-02 11:23:46

## Objects

### web.web_client_api.ui.barracks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/ui/barracks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "BARRACKS_CONSTANTS", 
    "BarracksWebApiMixin", 
    "Field", 
    "IItemsCache", 
    "ITEM_TYPES", 
    "REQ_CRITERIA", 
    "TManLocation", 
    "Tankman", 
    "VEHICLE_CLASS_TAGS", 
    "W2CSchema", 
    "WebCommandException", 
    "_ALL", 
    "_BarracksTabSchema", 
    "_LOCATION", 
    "_TANKMAN_ROLES", 
    "_VEHICLE_CLASSES", 
    "_isOverParam", 
    "_isValidParam", 
    "_isValidTankType", 
    "_isValidTankmanLocation", 
    "_isValidTankmanRole", 
    "_logger", 
    "_makeCriteria", 
    "absolute_import", 
    "basestring", 
    "dependency", 
    "first", 
    "logging", 
    "parseIntCompactDescr", 
    "shared_events", 
    "w2c"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.BARRACKS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "LOCATION_FILTERS", 
    "LOCATION_FILTER_BARRACKS", 
    "LOCATION_FILTER_BARRACKS_AND_TANKS", 
    "LOCATION_FILTER_DISMISSED", 
    "LOCATION_FILTER_NOT_RECRUITED", 
    "LOCATION_FILTER_TANKS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.BarracksWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BarracksWebApiMixin__itemsCache", 
    "openBarracks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.BarracksWebApiMixin.openBarracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.BarracksWebApiMixin"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.IItemsCache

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

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.ITEM_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### web.web_client_api.ui.barracks.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### web.web_client_api.ui.barracks.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.TManLocation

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

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.TManLocation._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.TManLocation"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.Tankman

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

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.ROLES

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman._Tankman__packSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman._buildSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman._buildSkillsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman._equippedSkinID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.allSkillsLearned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.availableSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.bigIconDynAccessorWithSkin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.bonusRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.bonusSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.bonusSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.bonusSkillsCountByRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.bonusSkillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.bonusSlotsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.brotherhoodIsActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.buildBonusSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.canHaveBoosterBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.canLearnSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.canUseSkillsInCurrentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.barracks.Tankman.combinedRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.crewLevelIncrease

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.currentVehicleSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.barracks.Tankman.descriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Vehicles, XML and Game Configuration

### web.web_client_api.ui.barracks.Tankman.dismissedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.earnedSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.earnedSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.efficiencyRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.extensionLessIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.extensionLessIconRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.firstUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.freeSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.freeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.freeSkillsNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.fullUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.getExtensionLessIconWithSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### web.web_client_api.ui.barracks.Tankman.getFullUserNameWithSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.getKpi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.getNextLevelXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.getNextSkillXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.getPossibleSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.getPossibleSkillsByRole

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### web.web_client_api.ui.barracks.Tankman.hasLowEfficiencyOnCurrentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### web.web_client_api.ui.barracks.Tankman.hasNewSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.hasSkillToLearn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.iconRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.isDismissed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.isFemale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.isInNativeTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.isInPremiumTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.ui.barracks.Tankman.isInSkin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.isInTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.isLockedByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### web.web_client_api.ui.barracks.Tankman.isMaxCurrentVehicleSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.barracks.Tankman.isMaxRoleEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.isMaxRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.isMaxSkillEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.isRestorable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.isSearchableByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.isSearchableBySkinName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.isUntrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.lastUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.loreDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.maxSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.nativeTankRealRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.newBonusSkillsCountByRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.newFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.newSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.rankUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.realRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.rebuildSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.roleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.roleUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.roles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.rolesInNativeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### web.web_client_api.ui.barracks.Tankman.selectedFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.setBrotherhoodActivity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.setCombinedRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, combinedRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.skillAlreadyLearned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.skillIsInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.skillRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.skills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.skillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.skillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.skillsEfficiencyXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.skillsInProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.skillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.skillsMap

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.skin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.skinID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks.Tankman.updateBonusesFromVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### web.web_client_api.ui.barracks.Tankman.vehicleBonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### web.web_client_api.ui.barracks.Tankman.vehicleDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Vehicles

### web.web_client_api.ui.barracks.Tankman.vehicleInvID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### web.web_client_api.ui.barracks.Tankman.vehicleNativeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### web.web_client_api.ui.barracks.Tankman.vehicleNativeType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### web.web_client_api.ui.barracks.Tankman.vehicleSlotIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### web.web_client_api.ui.barracks.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.WebCommandException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.ui.barracks._ALL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

all

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks._BarracksTabSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "location", 
    "role", 
    "tank_type"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks._isOverParam

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data, field)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks._isValidParam

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data, paramName, checkList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks._isValidTankType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks._isValidTankmanLocation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks._isValidTankmanRole

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.barracks._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.ui.barracks._makeCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (intCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.ui.barracks.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.parseIntCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.barracks.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- web.web_client_api.ui.barracks.WebCommandException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- web.web_client_api.ui.barracks.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.barracks - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- web.web_client_api.ui.barracks.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.barracks.Field - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Field.hasType (Runtime class dictionary)
- web.web_client_api.ui.barracks.Field - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.ui.barracks.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.ui.barracks.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.ui.barracks.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.ui.barracks.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.ui.barracks.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.ui.barracks.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.ui.barracks.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.ui.barracks.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.skillsCount (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.isRestorable (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.isInNativeTank (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.extensionLessIconRank (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.hasNewSkill (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.maxSkillsCount (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.getVehicle (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.skin (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.combinedRoles (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.vehicleDescr (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.iconRank (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.firstUserName (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.bonusSkillsCount (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.loreDescription (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.isInSkin (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.isLockedByVehicle (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.role (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.nationID (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.allSkillsLearned (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.itemTypeID (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.getDescription (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.skinID (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.isSearchableBySkinName (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.freeSkillsCount (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.lastUserName (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.extensionLessIcon (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.freeSkills (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.skillsEfficiency (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.earnedSkillsCount (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.isUntrained (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.roles (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.vehicleSlotIdx (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.skillRoles (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.isMaxRoleLevel (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.vehicleNativeType (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.skills (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.skillsInProgress (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman._equippedSkinID (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.invID (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.roleLevel (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.buildBonusSkills (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.itemTypeName (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.getNextLevelXpCost (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.isSearchableByName (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.ROLES (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.freeSkillsNames (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.availableSkills (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.rankUserName (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.vehicleNativeDescr (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.skillsLevels (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.setCombinedRoles (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.isInTank (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.skillIsInProgress (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.dismissedAt (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.skillAlreadyLearned (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.descriptor (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.getNextSkillXpCost (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.canLearnSkills (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.newSkillsCount (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.newFreeSkillsCount (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.getKpi (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.isDismissed (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman._buildSkills (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman._Tankman__packSkill (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.brotherhoodIsActive (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.bonusRoles (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.vehicleBonuses (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.crewLevelIncrease (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.vehicleInvID (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.bonusSlotsLevels (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman._buildSkillsMap (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.hasSkillToLearn (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.rebuildSkills (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.realRoleLevel (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.roleUserName (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.isInPremiumTank (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.icon (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.getPossibleSkills (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.bonusSkills (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.skillsMap (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.bonusSkillsLevels (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman._compare (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.isFemale (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.fullUserName (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman - **DECLARES_PROPERTY** -> web.web_client_api.ui.barracks.Tankman.earnedSkills (Runtime property descriptor)
- web.web_client_api.ui.barracks.BARRACKS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.barracks.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.barracks - **IMPORTS** -> logging (Runtime module namespace reference)
- web.web_client_api.ui.barracks - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.ui.barracks.TManLocation - **INHERITS** -> web.web_client_api.common._Enum (Runtime class __bases__)
- web.web_client_api.ui.barracks.TManLocation - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.TManLocation._member_type_ (Runtime class dictionary)
- web.web_client_api.ui.barracks - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- web.web_client_api.ui.barracks._BarracksTabSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.barracks - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.NONE (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.SHELL (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.SECRET (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.BADGE (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.ALL (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- web.web_client_api.ui.barracks.BarracksWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.barracks.BarracksWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.barracks.BarracksWebApiMixin.openBarracks (Runtime class dictionary)