# fun_random.gui.ingame_help

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.ingame_help
- **Objects:** 2
- **Updated:** 2026-12-02 10:59:49

## Objects

### fun_random.gui.ingame_help

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/ingame_help/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "HelpPagePriority", 
    "absolute_import", 
    "detailed_help_pages", 
    "fun_random_pages"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.ingame_help.HelpPagePriority

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "FUN_RANDOM"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.HelpPagePriority"
  ]
}

**Additional Topics:** User Interface

## Relationships

- fun_random.gui.ingame_help.HelpPagePriority - **INHERITS** -> gui.ingame_help.detailed_help_pages.HelpPagePriority (Runtime class __bases__)
- fun_random.gui.ingame_help - **IMPORTS** -> gui.ingame_help.detailed_help_pages (Runtime module namespace reference)
- fun_random.gui.ingame_help - **IMPORTS** -> fun_random.gui.ingame_help.fun_random_pages (Runtime module namespace reference)