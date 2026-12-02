# gui.impl.dialogs.sub_views.content.simple_text_content

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.dialogs.sub_views.content.simple_text_content
- **Objects:** 8
- **Updated:** 2026-12-02 11:06:15

## Objects

### gui.impl.dialogs.sub_views.content.simple_text_content

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/dialogs/sub_views/content/simple_text_content.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "R", 
    "SimpleText", 
    "SimpleTextContent", 
    "absolute_import"
  ]
}

### gui.impl.dialogs.sub_views.content.simple_text_content.R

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

### gui.impl.dialogs.sub_views.content.simple_text_content.SimpleText

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_LAYOUT_DYN_ACCESSOR", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "updateText"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.dialogs.sub_views.content.simple_text_content.SimpleText._LAYOUT_DYN_ACCESSOR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.content.simple_text_content.SimpleText"
}

**Additional Topics:** XML and Game Configuration

### gui.impl.dialogs.sub_views.content.simple_text_content.SimpleText._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text, imageSubstitutions, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.content.simple_text_content.SimpleText"
}

### gui.impl.dialogs.sub_views.content.simple_text_content.SimpleText.updateText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.content.simple_text_content.SimpleText"
}

### gui.impl.dialogs.sub_views.content.simple_text_content.SimpleTextContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LAYOUT_DYN_ACCESSOR", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.dialogs.sub_views.common.simple_text.SimpleText"
  ]
}

### gui.impl.dialogs.sub_views.content.simple_text_content.SimpleTextContent._LAYOUT_DYN_ACCESSOR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.content.simple_text_content.SimpleTextContent"
}

**Additional Topics:** XML and Game Configuration

## Relationships

- gui.impl.dialogs.sub_views.content.simple_text_content.SimpleText - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.simple_text_content.SimpleText - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.content.simple_text_content.SimpleText._onLoading (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.simple_text_content.SimpleText - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.content.simple_text_content.SimpleText.updateText (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.simple_text_content.SimpleText - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.content.simple_text_content.SimpleText._LAYOUT_DYN_ACCESSOR (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.simple_text_content.SimpleTextContent - **INHERITS** -> gui.impl.dialogs.sub_views.common.simple_text.SimpleText (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.simple_text_content.SimpleTextContent - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.content.simple_text_content.SimpleTextContent._LAYOUT_DYN_ACCESSOR (Runtime class dictionary)