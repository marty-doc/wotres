# account_helpers.Shop

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.Shop
- **Objects:** 124
- **Updated:** 2026-12-02 10:57:13

## Objects

### account_helpers.Shop

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/Shop.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "AccountCommands", 
    "AmmoIterator", 
    "BUY_VEHICLE_FLAG", 
    "Currency", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "Shop", 
    "SimpleCache", 
    "SoftException", 
    "SyncController", 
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
    "_subtractPrices", 
    "_summPrices", 
    "absolute_import", 
    "ceil", 
    "events", 
    "getNextBerthPackPrice", 
    "getNextSlotPrice", 
    "items", 
    "pickle", 
    "round_py2_style_int", 
    "tankmen", 
    "vehicles", 
    "viewitems", 
    "zip", 
    "zlib"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.AmmoIterator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.AmmoIterator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.AmmoIterator"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.BUY_VEHICLE_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "CREW", 
    "NONE", 
    "SHELLS"
  ], 
  "bases": []
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.Shop.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Progression and Economy, Store and Purchases

### account_helpers.Shop.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Currency"
}

**Additional Topics:** Localization and Text, Progression and Economy, Store and Purchases

### account_helpers.Shop.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Currency"
}

**Additional Topics:** Progression and Economy, Store and Purchases

### account_helpers.Shop.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Currency"
}

**Additional Topics:** Progression and Economy, Store and Purchases

### account_helpers.Shop.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Store and Purchases

### account_helpers.Shop.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 81, 
  "attribute_names": [
    "_Shop__getCacheRevision", 
    "_Shop__getNextSyncID", 
    "_Shop__getPriceFromCache", 
    "_Shop__getRentPacketsFromCache", 
    "_Shop__getSellPriceModifiersFromCache", 
    "_Shop__getValue", 
    "_Shop__getVehiclePriceFromCache", 
    "_Shop__onGetAmmoSellPriceResponse", 
    "_Shop__onGetComponentPriceResponse", 
    "_Shop__onGetComponentsPriceResponse", 
    "_Shop__onGetItemsResponse", 
    "_Shop__onGetPriceResponse", 
    "_Shop__onGetRentPacketsResponse", 
    "_Shop__onGetSellPriceModifiers", 
    "_Shop__onGetValueResponse", 
    "_Shop__onGetVehiclePriceResponse", 
    "_Shop__onGetVehiclesSellPriceResponse", 
    "_Shop__onSyncComplete", 
    "_Shop__onSyncDataReceived", 
    "_Shop__onSyncResponse", 
    "_Shop__sendSyncRequest", 
    "applyPremiumXPBonus", 
    "buy", 
    "buyAndEquipItem", 
    "buyAndEquipOutfit", 
    "buyAndEquipTankman", 
    "buyBattlePass", 
    "buyBattlePassLevels", 
    "buyBattlePassWithLevels", 
    "buyCustomizations", 
    "buyGoodie", 
    "buyTankman", 
    "buyTokenTankman", 
    "buyVehicle", 
    "getAllItems", 
    "getAmmoSellPrice", 
    "getBerthsPrices", 
    "getCache", 
    "getCacheRevision", 
    "getCamouflageCost", 
    "getChangeRoleCost", 
    "getComponentPrice", 
    "getComponentSellPrice", 
    "getComponentsSellPrice", 
    "getDailyXPFactor", 
    "getDropSkillsCost", 
    "getExchangeRate", 
    "getExchangeRateForShellsAndEqs", 
    "getFreeXPConversion", 
    "getFreeXPToTManXPRate", 
    "getNextBerthPackPrice", 
    "getNextSlotPrice", 
    "getPaidRemovalCost", 
    "getPlayerEmblemCost", 
    "getPlayerInscriptionCost", 
    "getPremiumCost", 
    "getPrice", 
    "getRentPackets", 
    "getSellPrice", 
    "getSellPriceModifiers", 
    "getSlotsPrices", 
    "getTankmanCost", 
    "getVehiclePrice", 
    "getVehicleSellPrice", 
    "getVehiclesSellPrices", 
    "isEnabledBuyingGoldEqsForCredits", 
    "isEnabledBuyingGoldShellsForCredits", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "resetC11nItemsNovelty", 
    "resynchronize", 
    "sellCustomizations", 
    "setAccount", 
    "synchronize", 
    "tradeInVehicle", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop._Shop__getCacheRevision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop._Shop__getNextSyncID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.Shop.Shop._Shop__getPriceFromCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop._Shop__getRentPacketsFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Networking and Protocols, Store and Purchases

### account_helpers.Shop.Shop._Shop__getSellPriceModifiersFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop._Shop__getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop._Shop__getVehiclePriceFromCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.Shop.Shop._Shop__onGetAmmoSellPriceResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resultID, ammo, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.Shop.Shop._Shop__onGetComponentPriceResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resultID, compDescr, isSellPrice, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Store and Purchases

### account_helpers.Shop.Shop._Shop__onGetComponentsPriceResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resultID, compDescrs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Store and Purchases

### account_helpers.Shop.Shop._Shop__onGetItemsResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resultID, itemTypeIdx, nationIdx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.Shop.Shop._Shop__onGetPriceResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resultID, typeCompDescr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.Shop.Shop._Shop__onGetRentPacketsResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resultID, typeCompDescr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, Store and Purchases

### account_helpers.Shop.Shop._Shop__onGetSellPriceModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resultID, compDescr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop._Shop__onGetValueResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resultID, key, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.Shop.Shop._Shop__onGetVehiclePriceResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resultID, vehCompDescr, isSellPrice, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### account_helpers.Shop.Shop._Shop__onGetVehiclesSellPriceResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resultID, vehCompDescrs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### account_helpers.Shop.Shop._Shop__onSyncComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncID, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.Shop.Shop._Shop__onSyncDataReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.Shop.Shop._Shop__onSyncResponse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.Shop.Shop._Shop__sendSyncRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncID, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Store and Purchases

### account_helpers.Shop.Shop.applyPremiumXPBonus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.buy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, nationIdx, itemShopID, count, goldForCredits, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.buyAndEquipItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID, compDescr, slotIdx, isPaidRemoval, gunCompDescr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.buyAndEquipOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID, outfitData, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.buyAndEquipTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID, slot, tmanCostTypeIdx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.Shop.Shop.buyBattlePass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID, chapterID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Battle Logic, Store and Purchases

### account_helpers.Shop.Shop.buyBattlePassLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID, chapterID, levels, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Battle Logic, Store and Purchases

### account_helpers.Shop.Shop.buyBattlePassWithLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID, chapterID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Battle Logic, Store and Purchases

### account_helpers.Shop.Shop.buyCustomizations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID, itemsCount, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.Shop.Shop.buyGoodie

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.buyTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationIdx, innationIdx, role, tmanCostTypeIdx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.Shop.Shop.buyTokenTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationIdx, innationIdx, role, tokenName, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.Shop.Shop.buyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationIdx, innationIdx, buyShells, consumablesLayout, recruitCrew, tmanCostTypeIdx, rentPeriod, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.Shop.Shop.getAllItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.getAmmoSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammo, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.getBerthsPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.getCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.getCacheRevision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.getCamouflageCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Store and Purchases

### account_helpers.Shop.Shop.getChangeRoleCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.getComponentPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compDescr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### account_helpers.Shop.Shop.getComponentSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compDescr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### account_helpers.Shop.Shop.getComponentsSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compDescrs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### account_helpers.Shop.Shop.getDailyXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.getDropSkillsCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Crew and Skills, Store and Purchases

### account_helpers.Shop.Shop.getExchangeRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.getExchangeRateForShellsAndEqs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Ballistics and Shells, Store and Purchases

### account_helpers.Shop.Shop.getFreeXPConversion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.getFreeXPToTManXPRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.getNextBerthPackPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, berths, berthsPrices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.getNextSlotPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots, slotsPrices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.getPaidRemovalCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.getPlayerEmblemCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.getPlayerInscriptionCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Vehicle Customization, Store and Purchases

### account_helpers.Shop.Shop.getPremiumCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeCompDescr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.getRentPackets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeCompDescr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Networking and Protocols, Store and Purchases

### account_helpers.Shop.Shop.getSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buyPrice, sellPriceModifiers, itemTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.getSellPriceModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compDescr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.getSlotsPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.getTankmanCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.Shop.Shop.getVehiclePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCompDescr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.Shop.Shop.getVehicleSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCompDescr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.Shop.Shop.getVehiclesSellPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCompDescrs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.Shop.Shop.isEnabledBuyingGoldEqsForCredits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Progression and Economy, Store and Purchases

### account_helpers.Shop.Shop.isEnabledBuyingGoldShellsForCredits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Ballistics and Shells, Progression and Economy, Store and Purchases

### account_helpers.Shop.Shop.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.resetC11nItemsNovelty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsList, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.resynchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.Shop.Shop.sellCustomizations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID, itemCD, count, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Store and Purchases

### account_helpers.Shop.Shop.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.Shop.synchronize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.Shop.Shop.tradeInVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID, nationIdx, innationIdx, buyShells, consumablesLayout, recruitCrew, tmanCostTypeIdx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.Shop.Shop.waitForSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.Shop"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.Shop.SimpleCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_SimpleCache__load", 
    "clear", 
    "get", 
    "getAccount", 
    "getData", 
    "getDescr", 
    "getFileName", 
    "save", 
    "setAccount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.SimpleCache._SimpleCache__load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.SimpleCache"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.SimpleCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.SimpleCache"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.SimpleCache.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.SimpleCache"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.SimpleCache.getAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.SimpleCache"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.SimpleCache.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.SimpleCache"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.SimpleCache.getDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.SimpleCache"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.SimpleCache.getFileName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.SimpleCache"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.SimpleCache.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.SimpleCache"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.SimpleCache.setAccount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.SimpleCache"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.SoftException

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

**Additional Topics:** Logging and Diagnostics, Store and Purchases

### account_helpers.Shop.SyncController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_SyncController__STREAM_ERRORS_LIMIT", 
    "_SyncController__onSyncResponse", 
    "_SyncController__onSyncStreamComplete", 
    "destroy", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Store and Purchases

### account_helpers.Shop.SyncController._SyncController__onSyncResponse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.SyncController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Store and Purchases

### account_helpers.Shop.SyncController._SyncController__onSyncStreamComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncID, isSuccess, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.SyncController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Store and Purchases

### account_helpers.Shop.SyncController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.SyncController"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Store and Purchases

### account_helpers.Shop.SyncController.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.SyncController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Missions and Objectives, Store and Purchases

### account_helpers.Shop._CHASSIS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Store and Purchases, Vehicle Physics and Movement

### account_helpers.Shop._ENGINE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop._EQUIPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop._FUEL_TANK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.Shop._GUN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop._OPTIONALDEVICE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

9

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### account_helpers.Shop._RADIO

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop._SHELL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Ballistics and Shells, Store and Purchases

### account_helpers.Shop._TANKMAN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.Shop._TURRET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Store and Purchases, Turrets and Guns

### account_helpers.Shop._VEHICLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Store and Purchases, Vehicles

### account_helpers.Shop._subtractPrices

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (price1, price2)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop._summPrices

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (price1, price2)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.ceil

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

ceil(x)

Return the ceiling of x as a float.
This is the smallest integral value >= x.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.events

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.Shop.getNextBerthPackPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (berths, berthsPrices)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.getNextSlotPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slots, slotsPrices)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Store and Purchases

### account_helpers.Shop.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### account_helpers.Shop.zip

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.Shop.zip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Shop.zip"
}

**Additional Topics:** Store and Purchases

## Relationships

- account_helpers.Shop.AmmoIterator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.Shop.AmmoIterator - **DECLARES_METHOD** -> account_helpers.Shop.AmmoIterator.next (Runtime class dictionary)
- account_helpers.Shop - **IMPORTS** -> zlib (Runtime module namespace reference)
- account_helpers.Shop - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.Shop.SyncController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.Shop.SyncController - **DECLARES_METHOD** -> account_helpers.Shop.SyncController.destroy (Runtime class dictionary)
- account_helpers.Shop.SyncController - **DECLARES_METHOD** -> account_helpers.Shop.SyncController._SyncController__onSyncStreamComplete (Runtime class dictionary)
- account_helpers.Shop.SyncController - **DECLARES_METHOD** -> account_helpers.Shop.SyncController._SyncController__onSyncResponse (Runtime class dictionary)
- account_helpers.Shop.SyncController - **DECLARES_METHOD** -> account_helpers.Shop.SyncController.request (Runtime class dictionary)
- account_helpers.Shop.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- account_helpers.Shop.zip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.Shop.zip - **DECLARES_METHOD** -> account_helpers.Shop.zip.next (Runtime class dictionary)
- account_helpers.Shop - **IMPORTS** -> items (Runtime module namespace reference)
- account_helpers.Shop - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- account_helpers.Shop - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- account_helpers.Shop.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.Shop.Currency - **DECLARES_METHOD** -> account_helpers.Shop.Currency.currencyExternalName (Runtime class dictionary)
- account_helpers.Shop.Currency - **DECLARES_METHOD** -> account_helpers.Shop.Currency.currencyInternalName (Runtime class dictionary)
- account_helpers.Shop.Currency - **DECLARES_METHOD** -> account_helpers.Shop.Currency.convertExternal (Runtime class dictionary)
- account_helpers.Shop.SimpleCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.Shop.SimpleCache - **DECLARES_METHOD** -> account_helpers.Shop.SimpleCache.getFileName (Runtime class dictionary)
- account_helpers.Shop.SimpleCache - **DECLARES_METHOD** -> account_helpers.Shop.SimpleCache.getData (Runtime class dictionary)
- account_helpers.Shop.SimpleCache - **DECLARES_METHOD** -> account_helpers.Shop.SimpleCache._SimpleCache__load (Runtime class dictionary)
- account_helpers.Shop.SimpleCache - **DECLARES_METHOD** -> account_helpers.Shop.SimpleCache.get (Runtime class dictionary)
- account_helpers.Shop.SimpleCache - **DECLARES_METHOD** -> account_helpers.Shop.SimpleCache.getAccount (Runtime class dictionary)
- account_helpers.Shop.SimpleCache - **DECLARES_METHOD** -> account_helpers.Shop.SimpleCache.clear (Runtime class dictionary)
- account_helpers.Shop.SimpleCache - **DECLARES_METHOD** -> account_helpers.Shop.SimpleCache.setAccount (Runtime class dictionary)
- account_helpers.Shop.SimpleCache - **DECLARES_METHOD** -> account_helpers.Shop.SimpleCache.getDescr (Runtime class dictionary)
- account_helpers.Shop.SimpleCache - **DECLARES_METHOD** -> account_helpers.Shop.SimpleCache.save (Runtime class dictionary)
- account_helpers.Shop.Shop - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop._Shop__onGetRentPacketsResponse (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getNextSlotPrice (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop._Shop__getCacheRevision (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.buyTankman (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop._Shop__onGetAmmoSellPriceResponse (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getDailyXPFactor (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop._Shop__onGetVehiclesSellPriceResponse (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop._Shop__getSellPriceModifiersFromCache (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getVehicleSellPrice (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getExchangeRate (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop._Shop__getNextSyncID (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getVehiclesSellPrices (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getCache (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop._Shop__onGetItemsResponse (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getComponentSellPrice (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.buyAndEquipOutfit (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getChangeRoleCost (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getRentPackets (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop._Shop__onSyncComplete (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop._Shop__onGetComponentsPriceResponse (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.buyAndEquipItem (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.sellCustomizations (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getComponentPrice (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.resetC11nItemsNovelty (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.buyCustomizations (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.buy (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.waitForSync (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop._Shop__onGetComponentPriceResponse (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.setAccount (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getFreeXPToTManXPRate (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.buyVehicle (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getPaidRemovalCost (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getComponentsSellPrice (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop._Shop__sendSyncRequest (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.buyBattlePassLevels (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop._Shop__onGetValueResponse (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.isEnabledBuyingGoldShellsForCredits (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop._Shop__getVehiclePriceFromCache (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.synchronize (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getBerthsPrices (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.isEnabledBuyingGoldEqsForCredits (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getTankmanCost (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getAmmoSellPrice (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop._Shop__onGetPriceResponse (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.applyPremiumXPBonus (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getSellPrice (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop._Shop__onSyncResponse (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getPlayerInscriptionCost (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getFreeXPConversion (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.tradeInVehicle (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getVehiclePrice (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.buyTokenTankman (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getExchangeRateForShellsAndEqs (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getAllItems (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getSellPriceModifiers (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop._Shop__getValue (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getSlotsPrices (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getPremiumCost (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.buyGoodie (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getPrice (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getCacheRevision (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getCamouflageCost (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.buyBattlePassWithLevels (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop._Shop__getPriceFromCache (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop._Shop__onGetVehiclePriceResponse (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop._Shop__onGetSellPriceModifiers (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.buyAndEquipTankman (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getNextBerthPackPrice (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop._Shop__onSyncDataReceived (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.resynchronize (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getDropSkillsCost (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.getPlayerEmblemCost (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop.buyBattlePass (Runtime class dictionary)
- account_helpers.Shop.Shop - **DECLARES_METHOD** -> account_helpers.Shop.Shop._Shop__getRentPacketsFromCache (Runtime class dictionary)
- account_helpers.Shop - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)
- account_helpers.Shop - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)