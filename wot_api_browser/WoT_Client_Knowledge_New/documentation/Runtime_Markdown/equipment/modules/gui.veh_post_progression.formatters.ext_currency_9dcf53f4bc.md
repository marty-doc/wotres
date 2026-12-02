# gui.veh_post_progression.formatters.ext_currency

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.veh_post_progression.formatters.ext_currency
- **Objects:** 5
- **Updated:** 2026-12-02 11:17:44

## Objects

### gui.veh_post_progression.formatters.ext_currency

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/veh_post_progression/formatters/ext_currency.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ExtendedCurrency", 
    "_EXTENDED_CURRENCY_TO_BW_FORMATTER", 
    "_EXTENDED_CURRENCY_TO_TEXT_STYLE", 
    "backport", 
    "formatExtendedCurrencyValue", 
    "getBWFormatter", 
    "getStyle", 
    "text_styles"
  ]
}

**Additional Topics:** Progression and Economy, User Interface

### gui.veh_post_progression.formatters.ext_currency.ExtendedCurrency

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

**Additional Topics:** Progression and Economy, User Interface

### gui.veh_post_progression.formatters.ext_currency.formatExtendedCurrencyValue

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, User Interface, Localization and Text

### gui.veh_post_progression.formatters.ext_currency.getBWFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currency)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, User Interface

### gui.veh_post_progression.formatters.ext_currency.getStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currency)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Vehicle Customization, User Interface

## Relationships

- gui.veh_post_progression.formatters.ext_currency.ExtendedCurrency - **INHERITS** -> gui.shared.money.Currency (Runtime class __bases__)
- gui.veh_post_progression.formatters.ext_currency - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.veh_post_progression.formatters.ext_currency - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)