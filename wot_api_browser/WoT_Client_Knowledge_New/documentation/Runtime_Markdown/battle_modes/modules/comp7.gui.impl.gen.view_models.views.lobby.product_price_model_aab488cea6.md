# comp7.gui.impl.gen.view_models.views.lobby.product_price_model

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/comp7.gui.impl.gen.view_models.views.lobby.product_price_model
- **Objects:** 13
- **Updated:** 2026-12-02 10:58:09

## Objects

### comp7.gui.impl.gen.view_models.views.lobby.product_price_model

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/product_price_model.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "PriceItemModel", 
    "ProductPriceModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIsEnough", 
    "getName", 
    "getValue", 
    "setIsEnough", 
    "setName", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel.getIsEnough

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel.setIsEnough

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.gen.view_models.views.lobby.product_price_model.ProductPriceModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getDiscountValue", 
    "setDiscountValue"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.price_item_model.PriceItemModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.gen.view_models.views.lobby.product_price_model.ProductPriceModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.product_price_model.ProductPriceModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.gen.view_models.views.lobby.product_price_model.ProductPriceModel.getDiscountValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.product_price_model.ProductPriceModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.gen.view_models.views.lobby.product_price_model.ProductPriceModel.setDiscountValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.product_price_model.ProductPriceModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

## Relationships

- comp7.gui.impl.gen.view_models.views.lobby.product_price_model.ProductPriceModel - **INHERITS** -> gui.impl.gen.view_models.common.price_item_model.PriceItemModel (Runtime class __bases__)
- comp7.gui.impl.gen.view_models.views.lobby.product_price_model.ProductPriceModel - **DECLARES_METHOD** -> comp7.gui.impl.gen.view_models.views.lobby.product_price_model.ProductPriceModel.setDiscountValue (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.product_price_model.ProductPriceModel - **DECLARES_METHOD** -> comp7.gui.impl.gen.view_models.views.lobby.product_price_model.ProductPriceModel._initialize (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.product_price_model.ProductPriceModel - **DECLARES_METHOD** -> comp7.gui.impl.gen.view_models.views.lobby.product_price_model.ProductPriceModel.getDiscountValue (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel - **DECLARES_METHOD** -> comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel.setValue (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel - **DECLARES_METHOD** -> comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel.setName (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel - **DECLARES_METHOD** -> comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel.setIsEnough (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel - **DECLARES_METHOD** -> comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel.getName (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel - **DECLARES_METHOD** -> comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel.getValue (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel - **DECLARES_METHOD** -> comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel.getIsEnough (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel - **DECLARES_METHOD** -> comp7.gui.impl.gen.view_models.views.lobby.product_price_model.PriceItemModel._initialize (Runtime class dictionary)