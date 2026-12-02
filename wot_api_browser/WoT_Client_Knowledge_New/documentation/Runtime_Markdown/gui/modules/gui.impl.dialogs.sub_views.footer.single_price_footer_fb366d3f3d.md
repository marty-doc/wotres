# gui.impl.dialogs.sub_views.footer.single_price_footer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.dialogs.sub_views.footer.single_price_footer
- **Objects:** 15
- **Updated:** 2026-12-02 11:06:15

## Objects

### gui.impl.dialogs.sub_views.footer.single_price_footer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/dialogs/sub_views/footer/single_price_footer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "R", 
    "SinglePrice", 
    "SinglePriceFooter", 
    "absolute_import"
  ]
}

### gui.impl.dialogs.sub_views.footer.single_price_footer.R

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

**Additional Topics:** XML and Game Configuration

### gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "LAYOUT_DYN_ACCESSOR", 
    "_SinglePrice__currencyTypeClass", 
    "_SinglePrice__price", 
    "_SinglePrice__showDiscountValue", 
    "_SinglePrice__size", 
    "_SinglePrice__text", 
    "_SinglePrice__updateViewModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_itemsCache", 
    "_moneyChangeHandler", 
    "_onLoading", 
    "createToolTipContent", 
    "setSize", 
    "setText", 
    "updatePrice", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice.LAYOUT_DYN_ACCESSOR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice"
}

**Additional Topics:** XML and Game Configuration

### gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice._SinglePrice__updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice"
}

### gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice"
}

### gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice._moneyChangeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice"
}

### gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice"
}

### gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice"
}

### gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice.setSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newSize)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice"
}

### gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice.setText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newText)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice"
}

### gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice.updatePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newPrice)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice"
}

### gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice"
}

### gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePriceFooter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "LAYOUT_DYN_ACCESSOR", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.dialogs.sub_views.common.single_price.SinglePrice"
  ]
}

### gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePriceFooter.LAYOUT_DYN_ACCESSOR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePriceFooter"
}

**Additional Topics:** XML and Game Configuration

## Relationships

- gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice.LAYOUT_DYN_ACCESSOR (Runtime class dictionary)
- gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice._finalize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice._onLoading (Runtime class dictionary)
- gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice.setText (Runtime class dictionary)
- gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice.viewModel (Runtime property descriptor)
- gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice.createToolTipContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice._SinglePrice__updateViewModel (Runtime class dictionary)
- gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice._moneyChangeHandler (Runtime class dictionary)
- gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice.updatePrice (Runtime class dictionary)
- gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice.setSize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePriceFooter - **INHERITS** -> gui.impl.dialogs.sub_views.common.single_price.SinglePrice (Runtime class __bases__)
- gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePriceFooter - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePriceFooter.LAYOUT_DYN_ACCESSOR (Runtime class dictionary)