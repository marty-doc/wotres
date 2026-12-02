# fun_random.gui.impl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.impl
- **Objects:** 9
- **Updated:** 2026-12-02 10:59:28

## Objects

### fun_random.gui.impl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/impl/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FunRandomLoadoutConstants", 
    "PANEL_SLOT_TOOLTIPS", 
    "ShellTooltipBuilder", 
    "absolute_import", 
    "gen", 
    "lobby", 
    "registerFunRandomImpl"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.impl.FunRandomLoadoutConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_ABILITIES_GROUP", 
    "FUN_RANDOM_CUSTOM_ABILITIES", 
    "FUN_RANDOM_CUSTOM_SHELLS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.impl.FunRandomLoadoutConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.FunRandomLoadoutConstants"
}

**Additional Topics:** User Interface

### fun_random.gui.impl.ShellTooltipBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ShellTooltipBuilder__loadoutController", 
    "_getInSlotTooltipAlias", 
    "_getSlotItem", 
    "_getTooltipSpecialAlias", 
    "getVehicle", 
    "itemsCache"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder"
  ]
}

**Additional Topics:** Ballistics and Shells, User Interface

### fun_random.gui.impl.ShellTooltipBuilder._getInSlotTooltipAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.ShellTooltipBuilder"
}

**Additional Topics:** Ballistics and Shells, User Interface

### fun_random.gui.impl.ShellTooltipBuilder._getSlotItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.ShellTooltipBuilder"
}

**Additional Topics:** Ballistics and Shells, User Interface

### fun_random.gui.impl.ShellTooltipBuilder._getTooltipSpecialAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.ShellTooltipBuilder"
}

**Additional Topics:** Ballistics and Shells, User Interface

### fun_random.gui.impl.ShellTooltipBuilder.getVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.ShellTooltipBuilder"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### fun_random.gui.impl.registerFunRandomImpl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- fun_random.gui.impl.ShellTooltipBuilder - **INHERITS** -> gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder (Runtime class __bases__)
- fun_random.gui.impl.ShellTooltipBuilder - **DECLARES_METHOD** -> fun_random.gui.impl.ShellTooltipBuilder._getSlotItem (Runtime class dictionary)
- fun_random.gui.impl.ShellTooltipBuilder - **DECLARES_METHOD** -> fun_random.gui.impl.ShellTooltipBuilder.getVehicle (Runtime class dictionary)
- fun_random.gui.impl.ShellTooltipBuilder - **DECLARES_METHOD** -> fun_random.gui.impl.ShellTooltipBuilder._getInSlotTooltipAlias (Runtime class dictionary)
- fun_random.gui.impl.ShellTooltipBuilder - **DECLARES_METHOD** -> fun_random.gui.impl.ShellTooltipBuilder._getTooltipSpecialAlias (Runtime class dictionary)
- fun_random.gui.impl.FunRandomLoadoutConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.FunRandomLoadoutConstants - **DECLARES_METHOD** -> fun_random.gui.impl.FunRandomLoadoutConstants._initialize (Runtime class dictionary)
- fun_random.gui.impl - **IMPORTS** -> fun_random.gui.impl.lobby (Runtime module namespace reference)
- fun_random.gui.impl - **IMPORTS** -> fun_random.gui.impl.gen (Runtime module namespace reference)