# gui.impl.lobby.personal_reserves

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.personal_reserves
- **Objects:** 27
- **Updated:** 2026-12-02 11:12:56

## Objects

### gui.impl.lobby.personal_reserves

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/personal_reserves/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "IGoodiesCache", 
    "ViewFlags", 
    "_CLAN_RESERVE_TO_GUI_TYPE", 
    "boosterActivationFlow", 
    "booster_tooltip", 
    "closeViewsWithFlags", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getStrongholdClanCardUrl", 
    "getViewSettings", 
    "personal_reserves_dialogs", 
    "personal_reserves_utils", 
    "quest_booster_tooltip", 
    "replace_none_kwargs", 
    "reserves_activation_view", 
    "reserves_constants", 
    "showStrongholds", 
    "states", 
    "tooltips"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.IGoodiesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.ViewFlags"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.boosterActivationFlow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.closeViewsWithFlags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ignoreViews, viewFlags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.personal_reserves.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.impl.lobby.personal_reserves.getStateMachineRegistrators

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.getStrongholdClanCardUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (clanDBID=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.impl.lobby.personal_reserves.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.personal_reserves.replace_none_kwargs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.showStrongholds

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url=, reloadView=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, User Interface

## Relationships

- gui.impl.lobby.personal_reserves - **IMPORTS** -> gui.impl.lobby.personal_reserves.tooltips (Runtime module namespace reference)
- gui.impl.lobby.personal_reserves.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.personal_reserves - **IMPORTS** -> gui.impl.lobby.personal_reserves.reserves_constants (Runtime module namespace reference)
- gui.impl.lobby.personal_reserves - **IMPORTS** -> gui.impl.lobby.personal_reserves.states (Runtime module namespace reference)
- gui.impl.lobby.personal_reserves - **IMPORTS** -> gui.impl.lobby.personal_reserves.booster_tooltip (Runtime module namespace reference)
- gui.impl.lobby.personal_reserves.replace_none_kwargs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_reserves - **IMPORTS** -> gui.impl.lobby.personal_reserves.reserves_activation_view (Runtime module namespace reference)
- gui.impl.lobby.personal_reserves - **IMPORTS** -> gui.impl.lobby.personal_reserves.quest_booster_tooltip (Runtime module namespace reference)
- gui.impl.lobby.personal_reserves - **IMPORTS** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs (Runtime module namespace reference)
- gui.impl.lobby.personal_reserves.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.IGoodiesCache.fini (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.IGoodiesCache.clear (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.IGoodiesCache.init (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.impl.lobby.personal_reserves - **IMPORTS** -> gui.impl.lobby.personal_reserves.personal_reserves_utils (Runtime module namespace reference)