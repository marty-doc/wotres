# gui.shared.formatters.icons

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.formatters.icons
- **Objects:** 65
- **Updated:** 2026-12-02 11:16:28

## Objects

### gui.shared.formatters.icons

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/formatters/icons.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 70, 
  "attribute_names": [
    "COMPONENTS", 
    "Currency", 
    "R", 
    "_IMG_TAG_TPL", 
    "_getIcon", 
    "absolute_import", 
    "actionBlue", 
    "actionRed", 
    "alert", 
    "alertBig", 
    "arrow", 
    "attention", 
    "awardList", 
    "backport", 
    "bpcoin", 
    "bpcoinBig", 
    "check", 
    "checkmark", 
    "clock", 
    "clockGold", 
    "credits", 
    "creditsBig", 
    "creditsExtraBig", 
    "crystal", 
    "crystalBig", 
    "crystalExtraBig", 
    "demountKit", 
    "divisor", 
    "doubleCheckmark", 
    "envelop", 
    "equipCoin", 
    "eventCoin", 
    "eventCoinBig", 
    "freeXP", 
    "freeXPExtraBig", 
    "getAbsoluteUrl", 
    "getRoleIcon", 
    "gold", 
    "goldBig", 
    "goldExtraBig", 
    "inProgress", 
    "info", 
    "lightning", 
    "makeHtmlString", 
    "makeImageTag", 
    "markerBlocked", 
    "noSeason", 
    "notAvailable", 
    "notAvailableRed", 
    "nut", 
    "nutStat", 
    "premiumIgrBig", 
    "premiumIgrSmall", 
    "quest", 
    "serverAlert", 
    "serverBlockerIcon", 
    "starYellow", 
    "swords", 
    "webLink", 
    "wotPlus", 
    "xp", 
    "xpCost", 
    "xpCostBig"
  ]
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.COMPONENTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 141, 
  "attribute_names": [
    "ACTION_BG_TOTAL", 
    "ACTION_PRICE_BG_SIMPLE", 
    "ALERT_ICON", 
    "ARROW_DISABLE", 
    "AT_SPG", 
    "AT_SPG_ELITE", 
    "BACK_GHOST", 
    "BACK_MAIN", 
    "BACK_PRIMARY", 
    "BACK_PRIMARY_GOLD", 
    "BACK_PRIMARY_GREEN", 
    "BACK_PRIMARY_RED", 
    "BACK_SECONDARY", 
    "BACK_TEXTFIELD", 
    "BOTTON_BACK_ARROW", 
    "BOTTON_BACK_SHINE", 
    "BUTTON_BACK_SHINE_FLIPPED", 
    "BUTTON_SLOT_ACTIVE", 
    "BUTTON_SLOT_DISABLED", 
    "BUTTON_SLOT_NORMAL", 
    "CHECKBOX_DISABLE", 
    "CHECKBOX_HOVER", 
    "CHECKBOX_L", 
    "CHECKBOX_L_GREEN", 
    "CHECKBOX_M", 
    "CHECKBOX_M_GREEN", 
    "CHECKBOX_S", 
    "CHECKBOX_SELECTION", 
    "CHECKBOX_S_GREEN", 
    "CHECKBOX_UP", 
    "CHECKBOX_XL", 
    "CHECKBOX_XL_GREEN", 
    "CLOSE_BTN_ICON", 
    "CM_ACCEPT_INVITATION", 
    "CM_ADD_TO_BLACKLIST", 
    "CM_ADD_TO_FRIENDS", 
    "CM_ADD_TO_SQUAD", 
    "CM_ARROW_DD", 
    "CM_COMMEND_BACK", 
    "CM_COMMEND_FIRST", 
    "CM_DISABLE_COMMUNICATIONS", 
    "CM_DISABLE_VOICE", 
    "CM_ENABLE_COMMUNICATIONS", 
    "CM_ENABLE_VOICE", 
    "CM_IN_SQUAD", 
    "CM_ITEM_ARROW_DOWN", 
    "CM_ITEM_ARROW_RIGHT", 
    "CM_ITEM_DISABLED", 
    "CM_ITEM_OVER", 
    "CM_ITEM_SUB_CIRCLE", 
    "CM_MENU_BACK", 
    "CM_MUTUAL_COMMENDATION", 
    "CM_OK_ICON", 
    "CM_OUTGOING_COMMENDATION", 
    "CM_REJECT_INVITATION", 
    "CM_REMOVE_FROM_BLACKLIST", 
    "CM_REMOVE_FROM_FRIENDS", 
    "CM_SEPARATE_BG", 
    "CM_SUB_CIRCLE", 
    "CM_SUB_ITEM_BG", 
    "CREDITS_ICON_1", 
    "CREDITS_ICON_2", 
    "CRYSTAL_16X16", 
    "DARK_GOLD_BACK", 
    "DROP_DOWN_BG", 
    "FILTER_ARROW", 
    "FLAG_JAPAN", 
    "FREE_XP_ICON_1", 
    "FREE_XP_ICON_2", 
    "GOLD_ICON_1", 
    "GOLD_ICON_2", 
    "HEAVY_TANK", 
    "HEAVY_TANK_ELITE", 
    "ICON_ARROW_DOWN_BIG", 
    "ICON_ARROW_DOWN_SMALL", 
    "ICON_BUTTON_SETTINGS_093", 
    "ICON_CHECKED", 
    "ICON_CHECKED_L", 
    "ICON_CHECKED_L_GREEN", 
    "ICON_CHECKED_M", 
    "ICON_CHECKED_M_GREEN", 
    "ICON_CHECKED_S", 
    "ICON_CHECKED_S_GREEN", 
    "ICON_CHECKED_XL", 
    "ICON_CHECKED_XL_GREEN", 
    "ICON_FLAG_JAPAN_28X16", 
    "ICON_LOADING", 
    "ICON_SELECTED_OFF", 
    "ICON_SELECTED_ON", 
    "INDICATOR_ALERT", 
    "INDICATOR_DOWN", 
    "INDICATOR_ERROR", 
    "INDICATOR_FOCUS", 
    "INDICATOR_HOVER", 
    "INDICATOR_OVER", 
    "INDICATOR_SELECTED", 
    "INDICATOR_SELECTED_BOX", 
    "INDICATOR_SELECTED_GREEN", 
    "INDICATOR_TOGGLE", 
    "INPUT_ALERT", 
    "ITEM_ACTIVE_ARROW", 
    "ITEM_ACTIVE_ARROW_DOWN", 
    "ITEM_ACTIVE_BACKGROUND", 
    "ITEM_ACTIVE_HIGHLIGHT", 
    "ITEM_ACTIVE_SHINE", 
    "LIGHT_TANK", 
    "LIGHT_TANK_ELITE", 
    "LIP_MID", 
    "MAIL_ICON", 
    "MEDIUM_TANK", 
    "MEDIUM_TANK_ELITE", 
    "NEW_ANCHOR_BUBBLE_X05", 
    "NEW_ANCHOR_TEXT_BUBBLE_X05", 
    "NEW_ANCHOR_TEXT_BUBBLE_X1", 
    "NEW_ANCHOR_TEXT_BUBBLE_X2", 
    "ORANGE_BIG_NORMAL", 
    "PASS_ICON", 
    "PIC_GREY_SHINE_HOVER", 
    "PIC_RED_SHINE_HOVER", 
    "PLUS_SMALL", 
    "POPOVER_ARROW_LEFT", 
    "POPOVER_ARROW_UP", 
    "POPOVER_BG", 
    "SEARCH_ICON", 
    "SEPARATOR", 
    "SPG", 
    "SPG_ELITE", 
    "STROKE", 
    "TAB_FLAGS_USSA", 
    "TEXTFIELD_BG", 
    "TEXT_BTN_STROKE", 
    "TOOLTIP_BACKGROUND", 
    "TOOL_TIP_SEPARATOR", 
    "TOP_BALANCE_BG", 
    "XP_COST_ICON_BIG", 
    "XP_DISCOUNT_BG_SIMPLE", 
    "XP_ICON_1"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Entities and Components

### gui.shared.formatters.icons.Currency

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

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.formatters.icons.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.icons.Currency"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.shared.formatters.icons.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.icons.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.formatters.icons.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.icons.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.formatters.icons.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.shared.formatters.icons._IMG_TAG_TPL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

<img src='{0}' width='{1}' height='{2}' vspace='{3}' hspace='{4}'/>

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons._getIcon

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.actionBlue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.actionRed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.alert

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vspace=-4)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.alertBig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vspace=-6)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.arrow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vspace=-5)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.attention

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vspace=-3)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.awardList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.bpcoin

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.bpcoinBig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.check

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vspace=-6, hspace=-6)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.checkmark

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vspace=-4)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.clock

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.clockGold

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.credits

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.formatters.icons.creditsBig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.formatters.icons.creditsExtraBig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.formatters.icons.crystal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.crystalBig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.crystalExtraBig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.demountKit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.divisor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vspace=-7)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.doubleCheckmark

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vspace=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.envelop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.equipCoin

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.eventCoin

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.formatters.icons.eventCoinBig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.formatters.icons.freeXP

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.freeXPExtraBig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.getAbsoluteUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.getRoleIcon

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.gold

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.goldBig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.goldExtraBig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.inProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vspace=-2)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.info

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.lightning

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vSpace=-4)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.makeImageTag

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.markerBlocked

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vspace=-2)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.shared.formatters.icons.noSeason

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.notAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.notAvailableRed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.nut

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.nutStat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.premiumIgrBig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.formatters.icons.premiumIgrSmall

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.formatters.icons.quest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.formatters.icons.serverAlert

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.formatters.icons.serverBlockerIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.formatters.icons.starYellow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vspace=-4)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.swords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vspace=-4)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.webLink

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.wotPlus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vspace=-3)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.xp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.xpCost

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.icons.xpCostBig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.formatters.icons - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.formatters.icons.COMPONENTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.icons.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.formatters.icons.Currency - **DECLARES_METHOD** -> gui.shared.formatters.icons.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.formatters.icons.Currency - **DECLARES_METHOD** -> gui.shared.formatters.icons.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.formatters.icons.Currency - **DECLARES_METHOD** -> gui.shared.formatters.icons.Currency.convertExternal (Runtime class dictionary)