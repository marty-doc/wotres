# comp7.gui.ingame_help.detailed_help_pages

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.gui.ingame_help.detailed_help_pages
- **Objects:** 20
- **Updated:** 2026-12-02 10:58:25

## Objects

### comp7.gui.ingame_help.detailed_help_pages

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/ingame_help/detailed_help_pages.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "Comp7CorePagesBuilder", 
    "Comp7PagesBuilder", 
    "HelpPagePriority", 
    "R", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.ingame_help.detailed_help_pages.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "COMP7", 
    "COMP7_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING_COMP7", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder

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

### comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._CORE_RES_ROOT_IMAGES

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._CORE_RES_ROOT_TEXTS

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

**Additional Topics:** XML and Game Configuration, User Interface, Localization and Text, Resources and Configuration

### comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, pageName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

**Additional Topics:** User Interface

### comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, pageName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

**Additional Topics:** User Interface

### comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, pageName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

**Additional Topics:** User Interface

### comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getPageResBranchImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, pageName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

**Additional Topics:** User Interface

### comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getPageResBranchTexts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, pageName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

**Additional Topics:** User Interface, Localization and Text

### comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, pageName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

**Additional Topics:** User Interface

### comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder.buildPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

**Additional Topics:** User Interface

### comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder.priority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

**Additional Topics:** User Interface

### comp7.gui.ingame_help.detailed_help_pages.Comp7PagesBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_MODE_RES_ROOT_IMAGES", 
    "_MODE_RES_ROOT_TEXTS", 
    "_PAGE_NAMES", 
    "_SUITABLE_CTX_KEYS", 
    "_collectHelpCtx", 
    "priority"
  ], 
  "bases": [
    "comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.ingame_help.detailed_help_pages.Comp7PagesBuilder._MODE_RES_ROOT_IMAGES

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.ingame_help.detailed_help_pages.Comp7PagesBuilder"
}

**Additional Topics:** XML and Game Configuration, Battle Modes and Scenarios, User Interface, Resources and Configuration

### comp7.gui.ingame_help.detailed_help_pages.Comp7PagesBuilder._MODE_RES_ROOT_TEXTS

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.ingame_help.detailed_help_pages.Comp7PagesBuilder"
}

**Additional Topics:** XML and Game Configuration, Battle Modes and Scenarios, User Interface, Localization and Text

### comp7.gui.ingame_help.detailed_help_pages.Comp7PagesBuilder._collectHelpCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, arenaVisitor, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.ingame_help.detailed_help_pages.Comp7PagesBuilder"
}

**Additional Topics:** User Interface

### comp7.gui.ingame_help.detailed_help_pages.Comp7PagesBuilder.priority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.ingame_help.detailed_help_pages.Comp7PagesBuilder"
}

**Additional Topics:** User Interface

### comp7.gui.ingame_help.detailed_help_pages.HelpPagePriority

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "COMP7"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.HelpPagePriority"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.ingame_help.detailed_help_pages.R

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

## Relationships

- comp7.gui.ingame_help.detailed_help_pages.HelpPagePriority - **INHERITS** -> gui.ingame_help.detailed_help_pages.HelpPagePriority (Runtime class __bases__)
- comp7.gui.ingame_help.detailed_help_pages.ARENA_GUI_TYPE - **INHERITS** -> constants.ARENA_GUI_TYPE (Runtime class __bases__)
- comp7.gui.ingame_help.detailed_help_pages.ARENA_GUI_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.ingame_help.detailed_help_pages.Comp7PagesBuilder - **INHERITS** -> comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder (Runtime class __bases__)
- comp7.gui.ingame_help.detailed_help_pages.Comp7PagesBuilder - **DECLARES_METHOD** -> comp7.gui.ingame_help.detailed_help_pages.Comp7PagesBuilder.priority (Runtime class dictionary)
- comp7.gui.ingame_help.detailed_help_pages.Comp7PagesBuilder - **DECLARES_METHOD** -> comp7.gui.ingame_help.detailed_help_pages.Comp7PagesBuilder._MODE_RES_ROOT_TEXTS (Runtime class dictionary)
- comp7.gui.ingame_help.detailed_help_pages.Comp7PagesBuilder - **DECLARES_METHOD** -> comp7.gui.ingame_help.detailed_help_pages.Comp7PagesBuilder._MODE_RES_ROOT_IMAGES (Runtime class dictionary)
- comp7.gui.ingame_help.detailed_help_pages.Comp7PagesBuilder - **DECLARES_METHOD** -> comp7.gui.ingame_help.detailed_help_pages.Comp7PagesBuilder._collectHelpCtx (Runtime class dictionary)
- comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder - **INHERITS** -> gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder - **DECLARES_METHOD** -> comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getPageResBranchTexts (Runtime class dictionary)
- comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder - **DECLARES_METHOD** -> comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getImage (Runtime class dictionary)
- comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder - **DECLARES_METHOD** -> comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getHeader (Runtime class dictionary)
- comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder - **DECLARES_METHOD** -> comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder.buildPages (Runtime class dictionary)
- comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder - **DECLARES_METHOD** -> comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder.priority (Runtime class dictionary)
- comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder - **DECLARES_METHOD** -> comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getDescr (Runtime class dictionary)
- comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder - **DECLARES_METHOD** -> comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getTitle (Runtime class dictionary)
- comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder - **DECLARES_METHOD** -> comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getPageResBranchImages (Runtime class dictionary)
- comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder - **DECLARES_METHOD** -> comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._CORE_RES_ROOT_IMAGES (Runtime class dictionary)
- comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder - **DECLARES_METHOD** -> comp7.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._CORE_RES_ROOT_TEXTS (Runtime class dictionary)