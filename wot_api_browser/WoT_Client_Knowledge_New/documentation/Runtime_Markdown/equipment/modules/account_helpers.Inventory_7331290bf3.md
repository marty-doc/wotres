# account_helpers.Inventory

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.Inventory
- **Objects:** 133
- **Updated:** 2026-12-02 10:57:13

## Objects

### account_helpers.Inventory

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/Inventory.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "AbilitiesHelper", 
    "AccountCommands", 
    "Event", 
    "Inventory", 
    "_CHASSIS", 
    "_ENGINE", 
    "_EQUIPMENT", 
    "_FUEL_TANK", 
    "_GUN", 
    "_OPTIONALDEVICE", 
    "_RADIO", 
    "_SHELL", 
    "_TANKMAN", 
    "_TURRET", 
    "_VEHICLE", 
    "_logger", 
    "absolute_import", 
    "array", 
    "chain", 
    "collections", 
    "getAmmoAsDict", 
    "items", 
    "logging", 
    "partial", 
    "range", 
    "synchronizeDicts", 
    "tankmen", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

### account_helpers.Inventory.AbilitiesHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "abilitiesManager", 
    "addPerks", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "resetPerks", 
    "setAccount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.Inventory.AbilitiesHelper.abilitiesManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Inventory.AbilitiesHelper"
}

### account_helpers.Inventory.AbilitiesHelper.addPerks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.AbilitiesHelper"
}

**Additional Topics:** Crew and Skills

### account_helpers.Inventory.AbilitiesHelper.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.AbilitiesHelper"
}

### account_helpers.Inventory.AbilitiesHelper.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.AbilitiesHelper"
}

### account_helpers.Inventory.AbilitiesHelper.resetPerks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.AbilitiesHelper"
}

**Additional Topics:** Crew and Skills

### account_helpers.Inventory.AbilitiesHelper.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.AbilitiesHelper"
}

### account_helpers.Inventory.Inventory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 81, 
  "attribute_names": [
    "_Inventory__changeTankmanRoleOnShopSynced", 
    "_Inventory__destroyModernizedOptDev", 
    "_Inventory__dropSkillsTmanOnShopSynced", 
    "_Inventory__easyTankEquipApplyOnShopSynced", 
    "_Inventory__equipOptDevsSequenceOnShopSynced", 
    "_Inventory__equipOptionDeviceOnShopSynced", 
    "_Inventory__freeXPToTankmanOnShopSynced", 
    "_Inventory__onGetCacheResponse", 
    "_Inventory__onGetItemsResponse", 
    "_Inventory__replacePassportOnShopSynced", 
    "_Inventory__respecTmanOnShopSynced", 
    "_Inventory__sellItemOnShopSynced", 
    "_Inventory__sellMultipleItemsOnShopSynced", 
    "_Inventory__sellVehicleOnShopSynced", 
    "_Inventory__setAndFillLayoutsOnShopSynced", 
    "_Inventory__setEquipmentSlotTypeOnShopSynched", 
    "_Inventory__upgradeOptDevOnShopSynced", 
    "addAllUniqueTankmen", 
    "addCrewSkin", 
    "addCustomizationItem", 
    "addExpiringGoodie", 
    "addGoodie", 
    "addMentoringLicense", 
    "addTankmanExperience", 
    "addTankmanSkill", 
    "addTankmanSkills", 
    "changeTankmanRole", 
    "changeVehicleSetting", 
    "changeVehicleSetupGroup", 
    "claimRewardForPostProgression", 
    "convertJunkTankmen", 
    "destroyModernizedOptDev", 
    "discardPostProgressionPairs", 
    "dismissTankman", 
    "dropTankmanSkills", 
    "earnAllSkillsForVehicleCrew", 
    "easyTankEquipApply", 
    "emptyBarracks", 
    "equip", 
    "equipCrewSkin", 
    "equipEquipments", 
    "equipOptDevsSequence", 
    "equipOptionalDevice", 
    "equipShells", 
    "equipTankman", 
    "equipTurret", 
    "fillAllTankmenSkills", 
    "freeXPToTankman", 
    "getCache", 
    "getCallbackProxy", 
    "getItems", 
    "giveAllTankmenMaxXp", 
    "obtainAll", 
    "obtainVehicle", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "purchasePostProgressionPair", 
    "purchasePostProgressionSteps", 
    "repair", 
    "replacePassport", 
    "resetAllTankmenSkills", 
    "respecTankman", 
    "returnCrew", 
    "sell", 
    "sellMultiple", 
    "sellVehicle", 
    "setAccount", 
    "setAndFillLayouts", 
    "setEquipmentSlotType", 
    "switchNation", 
    "switchPrebattleAmmoPanelAvailability", 
    "synchronize", 
    "transferTankmenXp", 
    "unequipCrewSkin", 
    "upgradeOptDev", 
    "useCrewBook"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.Inventory.Inventory._Inventory__changeTankmanRoleOnShopSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID, roleIdx, vehTypeCompDescr, groupID, groupSize, callback, resultID, shopRev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### account_helpers.Inventory.Inventory._Inventory__destroyModernizedOptDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID, deviceCompDescr, callback, resultID, shopRev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction

### account_helpers.Inventory.Inventory._Inventory__dropSkillsTmanOnShopSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID, dropSkillsCostIdx, callback, resultID, shopRev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases

### account_helpers.Inventory.Inventory._Inventory__easyTankEquipApplyOnShopSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, easyTankEquipData, callback, resultID, shopRev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### account_helpers.Inventory.Inventory._Inventory__equipOptDevsSequenceOnShopSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID, devices, callback, resultID, shopRev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.Inventory.Inventory._Inventory__equipOptionDeviceOnShopSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID, deviceCompDescr, slotIdx, isAllSetups, isPaidRemoval, callback, useDemountKit, resultID, shopRev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.Inventory.Inventory._Inventory__freeXPToTankmanOnShopSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID, freeXP, groupID, groupSize, callback, resultID, shopRev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### account_helpers.Inventory.Inventory._Inventory__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Client-Server Communication

### account_helpers.Inventory.Inventory._Inventory__onGetItemsResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Client-Server Communication

### account_helpers.Inventory.Inventory._Inventory__replacePassportOnShopSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID, isPremium, isFemale, fnGroupID, firstNameID, lnGroupID, lastNameID, iGroupID, iconID, callback, resultID, shopRev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.Inventory.Inventory._Inventory__respecTmanOnShopSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID, vehicleIntCD, tmanCostTypeIdx, groupID, groupSize, callback, resultID, shopRev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.Inventory.Inventory._Inventory__sellItemOnShopSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, itemInvID, count, callback, resultID, shopRev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.Inventory.Inventory._Inventory__sellMultipleItemsOnShopSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemList, callback, resultID, shopRev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.Inventory.Inventory._Inventory__sellVehicleOnShopSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclesSellData, callback, resultID, shopRev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### account_helpers.Inventory.Inventory._Inventory__setAndFillLayoutsOnShopSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID, shellsLayout, equipmentType, eqsLayout, callback, resultID, shopRev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.Inventory.Inventory._Inventory__setEquipmentSlotTypeOnShopSynched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID, slotID, callback, resultID, shopRev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.Inventory.Inventory._Inventory__upgradeOptDevOnShopSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevID, vehInvID, setupIdx, slotIdx, callback, resultID, shopRev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.Inventory.Inventory.addAllUniqueTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Vehicles

### account_helpers.Inventory.Inventory.addCrewSkin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Crew and Skills

### account_helpers.Inventory.Inventory.addCustomizationItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### account_helpers.Inventory.Inventory.addExpiringGoodie

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Store and Purchases

### account_helpers.Inventory.Inventory.addGoodie

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Store and Purchases

### account_helpers.Inventory.Inventory.addMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.addTankmanExperience

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Progression and Economy, Vehicles

### account_helpers.Inventory.Inventory.addTankmanSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID, utilizationType, skillName, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Crew and Skills, Vehicles

### account_helpers.Inventory.Inventory.addTankmanSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID, utilizationType, skillNames, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Crew and Skills, Vehicles

### account_helpers.Inventory.Inventory.changeTankmanRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID, roleIdx, vehTypeCompDescr, groupID, groupSize, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Vehicles

### account_helpers.Inventory.Inventory.changeVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID, setting, isOn, source, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Vehicles

### account_helpers.Inventory.Inventory.changeVehicleSetupGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Vehicles

### account_helpers.Inventory.Inventory.claimRewardForPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Progression and Economy

### account_helpers.Inventory.Inventory.convertJunkTankmen

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Vehicles

### account_helpers.Inventory.Inventory.destroyModernizedOptDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID, deviceCompDescr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction

### account_helpers.Inventory.Inventory.discardPostProgressionPairs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Progression and Economy

### account_helpers.Inventory.Inventory.dismissTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Vehicles

### account_helpers.Inventory.Inventory.dropTankmanSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID, dropSkillsCostIdx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Crew and Skills, Vehicles

### account_helpers.Inventory.Inventory.earnAllSkillsForVehicleCrew

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Crew and Skills, Vehicles

### account_helpers.Inventory.Inventory.easyTankEquipApply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, easyTankEquipData, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Vehicles

### account_helpers.Inventory.Inventory.emptyBarracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.equip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID, itemCompDescr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.equipCrewSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID, skinID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Crew and Skills

### account_helpers.Inventory.Inventory.equipEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID, eqs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.equipOptDevsSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID, devices, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.equipOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID, deviceCompDescr, slotIdx, isAllSetups, isPaidRemoval, callback, useDemountKit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.equipShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID, shells, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Ballistics and Shells

### account_helpers.Inventory.Inventory.equipTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID, slot, tmanInvID, groupID, groupSize, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Vehicles

### account_helpers.Inventory.Inventory.equipTurret

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID, turretCompDescr, gunCompDescr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Turrets and Guns

### account_helpers.Inventory.Inventory.fillAllTankmenSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Crew and Skills, Vehicles

### account_helpers.Inventory.Inventory.freeXPToTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID, freeXP, groupID, groupSize, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Vehicles

### account_helpers.Inventory.Inventory.getCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.getCallbackProxy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### account_helpers.Inventory.Inventory.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.giveAllTankmenMaxXp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Vehicles

### account_helpers.Inventory.Inventory.obtainAll

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.obtainVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Vehicles

### account_helpers.Inventory.Inventory.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.purchasePostProgressionPair

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Progression and Economy, Store and Purchases

### account_helpers.Inventory.Inventory.purchasePostProgressionSteps

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Progression and Economy, Store and Purchases

### account_helpers.Inventory.Inventory.repair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.replacePassport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID, isPremium, isFemale, fnGroupID, firstNameID, lnGroupID, lastNameID, iGroupID, iconID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.resetAllTankmenSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Crew and Skills, Vehicles

### account_helpers.Inventory.Inventory.respecTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID, vehicleIntCD, tmanCostTypeIdx, groupID, groupSize, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Vehicles

### account_helpers.Inventory.Inventory.returnCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Crew and Skills

### account_helpers.Inventory.Inventory.sell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, itemInvID, count, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.sellMultiple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemList, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.sellVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclesSellData, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Vehicles

### account_helpers.Inventory.Inventory.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.setAndFillLayouts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID, shellsLayout, eqsLayout, equipmentType, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.setEquipmentSlotType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.switchNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemName, nextItemName, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.switchPrebattleAmmoPanelAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Battle Logic, User Interface

### account_helpers.Inventory.Inventory.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Client-Server Communication

### account_helpers.Inventory.Inventory.transferTankmenXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sourceTmanID, targetTmanID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Vehicles

### account_helpers.Inventory.Inventory.unequipCrewSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Crew and Skills

### account_helpers.Inventory.Inventory.upgradeOptDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.useCrewBook

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crewBookCD, crewBookCount, vehInvID, tmanInvID, groupID, groupSize, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.Inventory"
}

**Additional Topics:** Crew and Skills

### account_helpers.Inventory._CHASSIS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Physics and Movement

### account_helpers.Inventory._ENGINE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### account_helpers.Inventory._EQUIPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### account_helpers.Inventory._FUEL_TANK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### account_helpers.Inventory._GUN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### account_helpers.Inventory._OPTIONALDEVICE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

9

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### account_helpers.Inventory._RADIO

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### account_helpers.Inventory._SHELL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Ballistics and Shells

### account_helpers.Inventory._TANKMAN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### account_helpers.Inventory._TURRET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Turrets and Guns

### account_helpers.Inventory._VEHICLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### account_helpers.Inventory._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Logging and Diagnostics

### account_helpers.Inventory.array

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

array(typecode [, initializer]) -> array

Return a new array whose items are restricted by typecode, and
initialized from the optional initializer value, which must be a list,
string or iterable over elements of the appropriate type.

Arrays represent basic values and behave very much like lists, except
the type of objects stored in them is constrained.

Methods:

append() -- append a new item to the end of the array
buffer_info() -- return information giving the current memory info
byteswap() -- byteswap all the items of the array
count() -- return number of occurrences of an object
extend() -- extend array by appending multiple elements from an iterable
fromfile() -- read items from a file object
fromlist() -- append items from the list
fromstring() -- append items from the string
index() -- return index of first occurrence of an object
insert() -- insert a new item into the array at a provided position
pop() -- remove and return item (default last)
read() -- DEPRECATED, use fromfile()
remove() -- remove first occurrence of an object
reverse() -- reverse the order of the items in the array
tofile() -- write all items to a file object
tolist() -- return the array converted to an ordinary list
tostring() -- return the array converted to a string
write() -- DEPRECATED, use tofile()

Attributes:

typecode -- the typecode character used to create the array
itemsize -- the length in bytes of one array item

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "append", 
    "buffer_info", 
    "byteswap", 
    "count", 
    "extend", 
    "fromfile", 
    "fromlist", 
    "fromstring", 
    "fromunicode", 
    "index", 
    "insert", 
    "itemsize", 
    "pop", 
    "read", 
    "remove", 
    "reverse", 
    "tofile", 
    "tolist", 
    "tostring", 
    "tounicode", 
    "typecode", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### account_helpers.Inventory.array.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

append(x)

Append new value x to the end of the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.array"
}

### account_helpers.Inventory.array.buffer_info

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

buffer_info() -> (address, length)

Return a tuple (address, length) giving the current memory address and
the length in items of the buffer used to hold array's contents
The length should be multiplied by the itemsize attribute to calculate
the buffer length in bytes.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.array"
}

**Additional Topics:** XML and Game Configuration

### account_helpers.Inventory.array.byteswap

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

byteswap()

Byteswap all items of the array.  If the items in the array are not 1, 2,
4, or 8 bytes in size, RuntimeError is raised.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.array"
}

### account_helpers.Inventory.array.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

count(x)

Return number of occurrences of x in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.array"
}

### account_helpers.Inventory.array.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

extend(array or iterable)

 Append items to the end of the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.array"
}

### account_helpers.Inventory.array.fromfile

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromfile(f, n)

Read n objects from the file object f and append them to the end of the
array.  Also called as read.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.array"
}

**Additional Topics:** Client-Server Communication

### account_helpers.Inventory.array.fromlist

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromlist(list)

Append items to array from list.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.array"
}

### account_helpers.Inventory.array.fromstring

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromstring(string)

Appends items from the string, interpreting it as an array of machine
values,as if it had been read from a file using the fromfile() method).

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.array"
}

### account_helpers.Inventory.array.fromunicode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromunicode(ustr)

Extends this array with data from the unicode string ustr.
The array must be a type 'u' array; otherwise a ValueError
is raised.  Use array.fromstring(ustr.decode(...)) to
append Unicode data to an array of some other type.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.array"
}

**Additional Topics:** Localization and Text

### account_helpers.Inventory.array.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

index(x)

Return index of first occurrence of x in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.array"
}

### account_helpers.Inventory.array.insert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

insert(i,x)

Insert a new item x into the array before position i.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.array"
}

### account_helpers.Inventory.array.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

pop([i])

Return the i-th element and delete it from the array. i defaults to -1.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.array"
}

### account_helpers.Inventory.array.read

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromfile(f, n)

Read n objects from the file object f and append them to the end of the
array.  Also called as read.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.array"
}

**Additional Topics:** Client-Server Communication

### account_helpers.Inventory.array.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

remove(x)

Remove the first occurrence of x in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.array"
}

### account_helpers.Inventory.array.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

reverse()

Reverse the order of the items in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.array"
}

### account_helpers.Inventory.array.tofile

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tofile(f)

Write all items (as machine values) to the file object f.  Also called as
write.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.array"
}

**Additional Topics:** Client-Server Communication

### account_helpers.Inventory.array.tolist

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tolist() -> list

Convert array to an ordinary list with the same items.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.array"
}

### account_helpers.Inventory.array.tostring

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tostring() -> string

Convert the array to an array of machine values and return the string
representation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.array"
}

### account_helpers.Inventory.array.tounicode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tounicode() -> unicode

Convert the array to a unicode string.  The array must be
a type 'u' array; otherwise a ValueError is raised.  Use
array.tostring().decode() to obtain a unicode string from
an array of some other type.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.array"
}

**Additional Topics:** Localization and Text

### account_helpers.Inventory.array.write

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tofile(f)

Write all items (as machine values) to the file object f.  Also called as
write.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.array"
}

**Additional Topics:** Client-Server Communication

### account_helpers.Inventory.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.Inventory.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.chain"
}

### account_helpers.Inventory.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.chain"
}

### account_helpers.Inventory.getAmmoAsDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ammo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.Inventory.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.Inventory.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### account_helpers.Inventory.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.range"
}

### account_helpers.Inventory.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.range"
}

### account_helpers.Inventory.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Inventory.range"
}

### account_helpers.Inventory.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Inventory.range"
}

### account_helpers.Inventory.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Inventory.range"
}

### account_helpers.Inventory.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Inventory.range"
}

### account_helpers.Inventory.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### account_helpers.Inventory.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### account_helpers.Inventory.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- account_helpers.Inventory.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.Inventory.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.Inventory.chain - **DECLARES_METHOD** -> account_helpers.Inventory.chain.from_iterable (Runtime class dictionary)
- account_helpers.Inventory.chain - **DECLARES_METHOD** -> account_helpers.Inventory.chain.next (Runtime class dictionary)
- account_helpers.Inventory - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- account_helpers.Inventory - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.Inventory.Inventory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.repair (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.emptyBarracks (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.equipOptionalDevice (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.earnAllSkillsForVehicleCrew (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.replacePassport (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.equipTurret (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory._Inventory__destroyModernizedOptDev (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.equip (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory._Inventory__setEquipmentSlotTypeOnShopSynched (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.getCallbackProxy (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory._Inventory__respecTmanOnShopSynced (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.dropTankmanSkills (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.equipCrewSkin (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.sellVehicle (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.changeVehicleSetting (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.obtainVehicle (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.addMentoringLicense (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.returnCrew (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory._Inventory__onGetCacheResponse (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.upgradeOptDev (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.changeVehicleSetupGroup (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.unequipCrewSkin (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.purchasePostProgressionPair (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.getCache (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory._Inventory__upgradeOptDevOnShopSynced (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.switchNation (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory._Inventory__sellItemOnShopSynced (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.fillAllTankmenSkills (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.convertJunkTankmen (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory._Inventory__freeXPToTankmanOnShopSynced (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.synchronize (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory._Inventory__setAndFillLayoutsOnShopSynced (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.transferTankmenXp (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.addExpiringGoodie (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.addTankmanSkills (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.equipTankman (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.changeTankmanRole (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.addCrewSkin (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.equipOptDevsSequence (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory._Inventory__sellVehicleOnShopSynced (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.equipEquipments (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.discardPostProgressionPairs (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.purchasePostProgressionSteps (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory._Inventory__easyTankEquipApplyOnShopSynced (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.sell (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory._Inventory__sellMultipleItemsOnShopSynced (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.switchPrebattleAmmoPanelAvailability (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory._Inventory__equipOptionDeviceOnShopSynced (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.setAndFillLayouts (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.useCrewBook (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.addCustomizationItem (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.addGoodie (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.dismissTankman (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.setEquipmentSlotType (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.obtainAll (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory._Inventory__changeTankmanRoleOnShopSynced (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.getItems (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.sellMultiple (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.freeXPToTankman (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.resetAllTankmenSkills (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.easyTankEquipApply (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.addTankmanSkill (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory._Inventory__equipOptDevsSequenceOnShopSynced (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.setAccount (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.addAllUniqueTankmen (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.equipShells (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.claimRewardForPostProgression (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.addTankmanExperience (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.respecTankman (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.giveAllTankmenMaxXp (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory._Inventory__onGetItemsResponse (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory._Inventory__dropSkillsTmanOnShopSynced (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory._Inventory__replacePassportOnShopSynced (Runtime class dictionary)
- account_helpers.Inventory.Inventory - **DECLARES_METHOD** -> account_helpers.Inventory.Inventory.destroyModernizedOptDev (Runtime class dictionary)
- account_helpers.Inventory.array - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.Inventory.array - **DECLARES_METHOD** -> account_helpers.Inventory.array.fromlist (Runtime class dictionary)
- account_helpers.Inventory.array - **DECLARES_METHOD** -> account_helpers.Inventory.array.tounicode (Runtime class dictionary)
- account_helpers.Inventory.array - **DECLARES_METHOD** -> account_helpers.Inventory.array.reverse (Runtime class dictionary)
- account_helpers.Inventory.array - **DECLARES_METHOD** -> account_helpers.Inventory.array.index (Runtime class dictionary)
- account_helpers.Inventory.array - **DECLARES_METHOD** -> account_helpers.Inventory.array.read (Runtime class dictionary)
- account_helpers.Inventory.array - **DECLARES_METHOD** -> account_helpers.Inventory.array.pop (Runtime class dictionary)
- account_helpers.Inventory.array - **DECLARES_METHOD** -> account_helpers.Inventory.array.tofile (Runtime class dictionary)
- account_helpers.Inventory.array - **DECLARES_METHOD** -> account_helpers.Inventory.array.tostring (Runtime class dictionary)
- account_helpers.Inventory.array - **DECLARES_METHOD** -> account_helpers.Inventory.array.remove (Runtime class dictionary)
- account_helpers.Inventory.array - **DECLARES_METHOD** -> account_helpers.Inventory.array.extend (Runtime class dictionary)
- account_helpers.Inventory.array - **DECLARES_METHOD** -> account_helpers.Inventory.array.fromunicode (Runtime class dictionary)
- account_helpers.Inventory.array - **DECLARES_METHOD** -> account_helpers.Inventory.array.append (Runtime class dictionary)
- account_helpers.Inventory.array - **DECLARES_METHOD** -> account_helpers.Inventory.array.count (Runtime class dictionary)
- account_helpers.Inventory.array - **DECLARES_METHOD** -> account_helpers.Inventory.array.buffer_info (Runtime class dictionary)
- account_helpers.Inventory.array - **DECLARES_METHOD** -> account_helpers.Inventory.array.fromstring (Runtime class dictionary)
- account_helpers.Inventory.array - **DECLARES_METHOD** -> account_helpers.Inventory.array.insert (Runtime class dictionary)
- account_helpers.Inventory.array - **DECLARES_METHOD** -> account_helpers.Inventory.array.write (Runtime class dictionary)
- account_helpers.Inventory.array - **DECLARES_METHOD** -> account_helpers.Inventory.array.tolist (Runtime class dictionary)
- account_helpers.Inventory.array - **DECLARES_METHOD** -> account_helpers.Inventory.array.byteswap (Runtime class dictionary)
- account_helpers.Inventory.array - **DECLARES_METHOD** -> account_helpers.Inventory.array.fromfile (Runtime class dictionary)
- account_helpers.Inventory.AbilitiesHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.Inventory.AbilitiesHelper - **DECLARES_METHOD** -> account_helpers.Inventory.AbilitiesHelper.addPerks (Runtime class dictionary)
- account_helpers.Inventory.AbilitiesHelper - **DECLARES_METHOD** -> account_helpers.Inventory.AbilitiesHelper.setAccount (Runtime class dictionary)
- account_helpers.Inventory.AbilitiesHelper - **DECLARES_METHOD** -> account_helpers.Inventory.AbilitiesHelper.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.Inventory.AbilitiesHelper - **DECLARES_METHOD** -> account_helpers.Inventory.AbilitiesHelper.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.Inventory.AbilitiesHelper - **DECLARES_METHOD** -> account_helpers.Inventory.AbilitiesHelper.resetPerks (Runtime class dictionary)
- account_helpers.Inventory.AbilitiesHelper - **DECLARES_PROPERTY** -> account_helpers.Inventory.AbilitiesHelper.abilitiesManager (Runtime property descriptor)
- account_helpers.Inventory - **IMPORTS** -> logging (Runtime module namespace reference)
- account_helpers.Inventory - **IMPORTS** -> items (Runtime module namespace reference)
- account_helpers.Inventory - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- account_helpers.Inventory - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- account_helpers.Inventory.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- account_helpers.Inventory.range - **DECLARES_METHOD** -> account_helpers.Inventory.range.count (Runtime class dictionary)
- account_helpers.Inventory.range - **DECLARES_METHOD** -> account_helpers.Inventory.range.index (Runtime class dictionary)
- account_helpers.Inventory.range - **DECLARES_PROPERTY** -> account_helpers.Inventory.range.stop (Runtime property descriptor)
- account_helpers.Inventory.range - **DECLARES_PROPERTY** -> account_helpers.Inventory.range.start (Runtime property descriptor)
- account_helpers.Inventory.range - **DECLARES_PROPERTY** -> account_helpers.Inventory.range.step (Runtime property descriptor)
- account_helpers.Inventory.range - **DECLARES_METHOD** -> account_helpers.Inventory.range._newrange__getitem_slice (Runtime class dictionary)
- account_helpers.Inventory - **IMPORTS** -> collections (Runtime module namespace reference)
- account_helpers.Inventory - **IMPORTS** -> typing (Runtime module namespace reference)
- account_helpers.Inventory - **IMPORTS** -> Event (Runtime module namespace reference)