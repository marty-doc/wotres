# gui.doc_loaders

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.doc_loaders
- **Objects:** 2
- **Updated:** 2026-12-02 11:04:57

## Objects

### gui.doc_loaders

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/doc_loaders/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "EULAVersionLoader", 
    "GuiColorsLoader", 
    "GuiDirReader", 
    "GuiSoundsLoader", 
    "WindowsStoredDataLoader", 
    "_xml", 
    "absolute_import", 
    "badges_loader", 
    "battle_royale_settings_loader", 
    "blur_loader", 
    "hints_layout", 
    "manual_xml_data_reader", 
    "messages_panel_reader", 
    "prebattle_tips_loader", 
    "readDict", 
    "surveys_loader"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.readDict

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.doc_loaders - **IMPORTS** -> gui.doc_loaders.surveys_loader (Runtime module namespace reference)
- gui.doc_loaders - **IMPORTS** -> gui.doc_loaders.messages_panel_reader (Runtime module namespace reference)
- gui.doc_loaders - **IMPORTS** -> gui.doc_loaders.GuiDirReader (Runtime module namespace reference)
- gui.doc_loaders - **IMPORTS** -> gui.doc_loaders.blur_loader (Runtime module namespace reference)
- gui.doc_loaders - **IMPORTS** -> gui.doc_loaders.GuiSoundsLoader (Runtime module namespace reference)
- gui.doc_loaders - **IMPORTS** -> gui.doc_loaders.prebattle_tips_loader (Runtime module namespace reference)
- gui.doc_loaders - **IMPORTS** -> gui.doc_loaders.badges_loader (Runtime module namespace reference)
- gui.doc_loaders - **IMPORTS** -> gui.doc_loaders.WindowsStoredDataLoader (Runtime module namespace reference)
- gui.doc_loaders - **IMPORTS** -> gui.doc_loaders.EULAVersionLoader (Runtime module namespace reference)
- gui.doc_loaders - **IMPORTS** -> items._xml (Runtime module namespace reference)
- gui.doc_loaders - **IMPORTS** -> gui.doc_loaders.manual_xml_data_reader (Runtime module namespace reference)
- gui.doc_loaders - **IMPORTS** -> gui.doc_loaders.GuiColorsLoader (Runtime module namespace reference)
- gui.doc_loaders - **IMPORTS** -> gui.doc_loaders.battle_royale_settings_loader (Runtime module namespace reference)
- gui.doc_loaders - **IMPORTS** -> gui.doc_loaders.hints_layout (Runtime module namespace reference)