# gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade
- **Objects:** 8
- **Updated:** 2026-12-02 11:11:47

## Objects

### gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/dialogs/contents/multiple_items_content_to_upgrade.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ConfirmedItemsToUpgradePacker", 
    "MultipleItemsContent", 
    "MultipleItemsContentToUpgrade", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.ConfirmedItemsToUpgradePacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getItemClass"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_items_packer.ConfirmedItemsPacker"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.ConfirmedItemsToUpgradePacker._getItemClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.ConfirmedItemsToUpgradePacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_confirmedItemsPacker", 
    "_determineItemsType", 
    "_fillItems", 
    "_items", 
    "_itemsType", 
    "onLoading"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent._determineItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent._fillItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, array)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent.onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContentToUpgrade

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.contents.multiple_items_content.MultipleItemsContent"
  ]
}

**Additional Topics:** User Interface

## Relationships

- gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.ConfirmedItemsToUpgradePacker - **INHERITS** -> gui.impl.lobby.dialogs.auxiliary.confirmed_items_packer.ConfirmedItemsPacker (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.ConfirmedItemsToUpgradePacker - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.ConfirmedItemsToUpgradePacker._getItemClass (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContentToUpgrade - **INHERITS** -> gui.impl.lobby.dialogs.contents.multiple_items_content.MultipleItemsContent (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent - **INHERITS** -> gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent._fillItems (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent._determineItemsType (Runtime class dictionary)