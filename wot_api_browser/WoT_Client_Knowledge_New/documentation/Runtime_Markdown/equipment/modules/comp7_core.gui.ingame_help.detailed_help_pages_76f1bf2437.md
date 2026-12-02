# comp7_core.gui.ingame_help.detailed_help_pages

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_core.gui.ingame_help.detailed_help_pages
- **Objects:** 23
- **Updated:** 2026-12-02 10:58:34

## Objects

### comp7_core.gui.ingame_help.detailed_help_pages

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/comp7_core/gui/ingame_help/detailed_help_pages.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "Comp7CorePagesBuilder", 
    "DetailedHelpPagesBuilder", 
    "R", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "addPage", 
    "backport", 
    "text_styles"
  ]
}

**Additional Topics:** User Interface

### comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_CORE_RES_ROOT_IMAGES", 
    "_CORE_RES_ROOT_TEXTS", 
    "_MODE_RES_ROOT_IMAGES", 
    "_MODE_RES_ROOT_TEXTS", 
    "_PAGE_NAMES", 
    "_getDescr", 
    "_getHeader", 
    "_getImage", 
    "_getPageResBranchImages", 
    "_getPageResBranchTexts", 
    "_getTitle", 
    "buildPages", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
  ]
}

**Additional Topics:** User Interface

### comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._CORE_RES_ROOT_IMAGES

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._CORE_RES_ROOT_TEXTS

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

**Additional Topics:** XML and Game Configuration, User Interface, Localization and Text, Resources and Configuration

### comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, pageName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

**Additional Topics:** User Interface

### comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, pageName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

**Additional Topics:** User Interface

### comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, pageName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

**Additional Topics:** User Interface

### comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getPageResBranchImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, pageName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

**Additional Topics:** User Interface

### comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getPageResBranchTexts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, pageName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

**Additional Topics:** User Interface, Localization and Text

### comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, pageName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

**Additional Topics:** User Interface

### comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder.buildPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

**Additional Topics:** User Interface

### comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder.priority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

**Additional Topics:** User Interface

### comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SUITABLE_CTX_KEYS", 
    "_buildKey", 
    "_collectHelpCtx", 
    "buildPages", 
    "collectHelpCtx", 
    "isExclusive", 
    "isSuitableForCtx", 
    "priority"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder._buildKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
}

**Additional Topics:** User Interface

### comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder._collectHelpCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, arenaVisitor, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
}

**Additional Topics:** User Interface

### comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.buildPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
}

**Additional Topics:** User Interface

### comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.collectHelpCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, arenaVisitor, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
}

**Additional Topics:** User Interface

### comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.isExclusive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
}

**Additional Topics:** User Interface

### comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.isSuitableForCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
}

**Additional Topics:** User Interface

### comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.priority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
}

**Additional Topics:** User Interface

### comp7_core.gui.ingame_help.detailed_help_pages.R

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

### comp7_core.gui.ingame_help.detailed_help_pages.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface

### comp7_core.gui.ingame_help.detailed_help_pages.addPage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- comp7_core.gui.ingame_help.detailed_help_pages - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder - **INHERITS** -> gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder - **DECLARES_METHOD** -> comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getPageResBranchTexts (Runtime class dictionary)
- comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder - **DECLARES_METHOD** -> comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getImage (Runtime class dictionary)
- comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder - **DECLARES_METHOD** -> comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getHeader (Runtime class dictionary)
- comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder - **DECLARES_METHOD** -> comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder.buildPages (Runtime class dictionary)
- comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder - **DECLARES_METHOD** -> comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder.priority (Runtime class dictionary)
- comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder - **DECLARES_METHOD** -> comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getDescr (Runtime class dictionary)
- comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder - **DECLARES_METHOD** -> comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getTitle (Runtime class dictionary)
- comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder - **DECLARES_METHOD** -> comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getPageResBranchImages (Runtime class dictionary)
- comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder - **DECLARES_METHOD** -> comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._CORE_RES_ROOT_IMAGES (Runtime class dictionary)
- comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder - **DECLARES_METHOD** -> comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._CORE_RES_ROOT_TEXTS (Runtime class dictionary)
- comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder - **DECLARES_METHOD** -> comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.isSuitableForCtx (Runtime class dictionary)
- comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder - **DECLARES_METHOD** -> comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.buildPages (Runtime class dictionary)
- comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder - **DECLARES_METHOD** -> comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder._collectHelpCtx (Runtime class dictionary)
- comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder - **DECLARES_METHOD** -> comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.priority (Runtime class dictionary)
- comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder - **DECLARES_METHOD** -> comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.collectHelpCtx (Runtime class dictionary)
- comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder - **DECLARES_METHOD** -> comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.isExclusive (Runtime class dictionary)
- comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder - **DECLARES_METHOD** -> comp7_core.gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder._buildKey (Runtime class dictionary)
- comp7_core.gui.ingame_help.detailed_help_pages - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)