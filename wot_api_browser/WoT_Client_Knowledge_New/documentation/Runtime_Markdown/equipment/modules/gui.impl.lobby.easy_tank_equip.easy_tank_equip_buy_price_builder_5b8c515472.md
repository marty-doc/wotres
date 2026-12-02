# gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder
- **Objects:** 11
- **Updated:** 2026-12-02 11:11:59

## Objects

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_buy_price_builder.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BuyPriceModelBuilder", 
    "Currency", 
    "EasyTankEquipBuyPriceModelBuilder", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_createPriceItemModel", 
    "_itemsCache", 
    "fillPriceItemModel", 
    "fillPriceModel"
  ], 
  "bases": [
    "gui.impl.wrappers.user_compound_price_model.PriceModelBuilder"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder._createPriceItemModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder.fillPriceItemModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder.fillPriceModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency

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

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.EasyTankEquipBuyPriceModelBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getCurrencyIterator"
  ], 
  "bases": [
    "gui.impl.wrappers.user_compound_price_model.BuyPriceModelBuilder"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.EasyTankEquipBuyPriceModelBuilder._getCurrencyIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.EasyTankEquipBuyPriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

## Relationships

- gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.EasyTankEquipBuyPriceModelBuilder - **INHERITS** -> gui.impl.wrappers.user_compound_price_model.BuyPriceModelBuilder (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.EasyTankEquipBuyPriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.EasyTankEquipBuyPriceModelBuilder._getCurrencyIterator (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder - **INHERITS** -> gui.impl.wrappers.user_compound_price_model.PriceModelBuilder (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder._createPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder.fillPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder.fillPriceModel (Runtime class dictionary)