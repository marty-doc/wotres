# items.item_price

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.item_price
- **Objects:** 9
- **Updated:** 2026-12-02 11:20:13

## Objects

### items.item_price

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/item_price.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "Credits", 
    "Gold", 
    "PRICE_TYPE", 
    "absolute_import", 
    "getItemPrice", 
    "getNextBerthPackPrice", 
    "getNextSlotPrice", 
    "old_div", 
    "viewvalues"
  ]
}

### items.item_price.Credits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

**Additional Topics:** Progression and Economy

### items.item_price.Gold

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

### items.item_price.PRICE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "DEFAULT", 
    "PERSONAL", 
    "PROMO"
  ], 
  "bases": []
}

### items.item_price.getItemPrice

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.item_price.getNextBerthPackPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (berths, berthsPrices)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.item_price.getNextSlotPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slots, slotsPrices)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.item_price.old_div

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.item_price.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- items.item_price.Gold - **INHERITS** -> goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- items.item_price.Credits - **INHERITS** -> goodies.GoodieResources.GoodieResource (Runtime class __bases__)