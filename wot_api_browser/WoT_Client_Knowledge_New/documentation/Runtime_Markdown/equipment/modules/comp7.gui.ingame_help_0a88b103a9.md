# comp7.gui.ingame_help

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.gui.ingame_help
- **Objects:** 2
- **Updated:** 2026-12-02 10:58:25

## Objects

### comp7.gui.ingame_help

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/ingame_help/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HelpPagePriority", 
    "absolute_import", 
    "detailed_help_pages"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.ingame_help.HelpPagePriority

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

## Relationships

- comp7.gui.ingame_help.HelpPagePriority - **INHERITS** -> gui.ingame_help.detailed_help_pages.HelpPagePriority (Runtime class __bases__)
- comp7.gui.ingame_help - **IMPORTS** -> comp7.gui.ingame_help.detailed_help_pages (Runtime module namespace reference)