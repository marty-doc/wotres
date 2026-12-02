# gui.veh_post_progression.models.purchase

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.veh_post_progression.models.purchase
- **Objects:** 24
- **Updated:** 2026-12-02 11:17:46

## Objects

### gui.veh_post_progression.models.purchase

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/veh_post_progression/models/purchase.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ExtendedMoney", 
    "IWalletController", 
    "PurchaseCheckResult", 
    "PurchaseProvider", 
    "VALID_CHECK_RESULT", 
    "_ExtCurrency", 
    "_ExtEconomyCode", 
    "_exchangeCredits", 
    "dependency", 
    "isLongDisconnectedFromCenter", 
    "namedtuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.purchase.ExtendedMoney

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "freeXP", 
    "isXPCompound", 
    "toMoneyTuple", 
    "vehXP", 
    "xp"
  ], 
  "bases": [
    "gui.shared.money.Money"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.purchase.ExtendedMoney.freeXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.purchase.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.purchase.ExtendedMoney.isXPCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.purchase.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.purchase.ExtendedMoney.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.purchase.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.purchase.ExtendedMoney.vehXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.purchase.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.purchase.ExtendedMoney.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.purchase.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.purchase.IWalletController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.purchase.IWalletController.componentsStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.purchase.IWalletController"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables, Progression and Economy

### gui.veh_post_progression.models.purchase.IWalletController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.purchase.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.purchase.IWalletController.isNotAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.purchase.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.purchase.IWalletController.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.purchase.IWalletController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.purchase.IWalletController.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.purchase.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.purchase.PurchaseCheckResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.veh_post_progression.models.purchase.PurchaseCheckResult"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.purchase.PurchaseProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_EXCHANGE_PROCESSORS", 
    "_PurchaseProvider__wallet", 
    "isEnoughMoney", 
    "mayConsume", 
    "mayConsumeWithExhange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.purchase.PurchaseProvider.isEnoughMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, balance, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.purchase.PurchaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.purchase.PurchaseProvider.mayConsume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, balance, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.purchase.PurchaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.purchase.PurchaseProvider.mayConsumeWithExhange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, balance, price, creditsRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.purchase.PurchaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.purchase.VALID_CHECK_RESULT

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.veh_post_progression.models.purchase.PurchaseCheckResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.purchase._ExtCurrency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BY_WEIGHT", 
    "FREE_XP", 
    "VEH_XP", 
    "XP"
  ], 
  "bases": [
    "gui.shared.money.Currency"
  ]
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface, Store and Purchases

### gui.veh_post_progression.models.purchase._ExtEconomyCode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "COMPOUND_PRICE", 
    "MOD_PERSISTENT", 
    "MULTI_NOT_EMPTY", 
    "MULTI_NOT_EXISTS", 
    "MULTI_NOT_PURCHASED", 
    "NOT_ENOUGH_CURRENCIES", 
    "NOT_ENOUGH_FREE_XP", 
    "NOT_ENOUGH_VEH_XP", 
    "NOT_ENOUGH_XP", 
    "STEP_LOCKED", 
    "STEP_RECIEVED", 
    "STEP_RESTRICTED", 
    "XP_COMPOUND_PRICE"
  ], 
  "bases": [
    "gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE"
  ]
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface, Store and Purchases

### gui.veh_post_progression.models.purchase._exchangeCredits

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (balance, creditsRate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface, Store and Purchases

### gui.veh_post_progression.models.purchase.isLongDisconnectedFromCenter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.purchase.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

## Relationships

- gui.veh_post_progression.models.purchase._ExtEconomyCode - **INHERITS** -> gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE (Runtime class __bases__)
- gui.veh_post_progression.models.purchase.PurchaseCheckResult - **INHERITS** -> gui.veh_post_progression.models.purchase.PurchaseCheckResult (Runtime class __bases__)
- gui.veh_post_progression.models.purchase._ExtCurrency - **INHERITS** -> gui.shared.money.Currency (Runtime class __bases__)
- gui.veh_post_progression.models.purchase - **EXPOSES_RUNTIME_INSTANCE** -> gui.veh_post_progression.models.purchase.PurchaseCheckResult (Instance found in module global namespace)
- gui.veh_post_progression.models.purchase.ExtendedMoney - **INHERITS** -> gui.shared.money.Money (Runtime class __bases__)
- gui.veh_post_progression.models.purchase.ExtendedMoney - **DECLARES_METHOD** -> gui.veh_post_progression.models.purchase.ExtendedMoney.isXPCompound (Runtime class dictionary)
- gui.veh_post_progression.models.purchase.ExtendedMoney - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.purchase.ExtendedMoney.freeXP (Runtime property descriptor)
- gui.veh_post_progression.models.purchase.ExtendedMoney - **DECLARES_METHOD** -> gui.veh_post_progression.models.purchase.ExtendedMoney.toMoneyTuple (Runtime class dictionary)
- gui.veh_post_progression.models.purchase.ExtendedMoney - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.purchase.ExtendedMoney.vehXP (Runtime property descriptor)
- gui.veh_post_progression.models.purchase.ExtendedMoney - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.purchase.ExtendedMoney.xp (Runtime property descriptor)
- gui.veh_post_progression.models.purchase - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.veh_post_progression.models.purchase.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.veh_post_progression.models.purchase.IWalletController - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.purchase.IWalletController.status (Runtime property descriptor)
- gui.veh_post_progression.models.purchase.IWalletController - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.purchase.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.veh_post_progression.models.purchase.IWalletController - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.purchase.IWalletController.isAvailable (Runtime property descriptor)
- gui.veh_post_progression.models.purchase.IWalletController - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.purchase.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.veh_post_progression.models.purchase.IWalletController - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.purchase.IWalletController.isSyncing (Runtime property descriptor)
- gui.veh_post_progression.models.purchase.PurchaseProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.purchase.PurchaseProvider - **DECLARES_METHOD** -> gui.veh_post_progression.models.purchase.PurchaseProvider.mayConsumeWithExhange (Runtime class dictionary)
- gui.veh_post_progression.models.purchase.PurchaseProvider - **DECLARES_METHOD** -> gui.veh_post_progression.models.purchase.PurchaseProvider.mayConsume (Runtime class dictionary)
- gui.veh_post_progression.models.purchase.PurchaseProvider - **DECLARES_METHOD** -> gui.veh_post_progression.models.purchase.PurchaseProvider.isEnoughMoney (Runtime class dictionary)