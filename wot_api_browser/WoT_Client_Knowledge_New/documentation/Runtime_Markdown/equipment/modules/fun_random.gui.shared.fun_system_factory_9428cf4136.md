# fun_random.gui.shared.fun_system_factory

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.shared.fun_system_factory
- **Objects:** 16
- **Updated:** 2026-12-02 10:59:53

## Objects

### fun_random.gui.shared.fun_system_factory

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/shared/fun_system_factory.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CollectEventsManager", 
    "FunFactoryConstants", 
    "absolute_import", 
    "collectBattleResultsMessageSubFormatter", 
    "collectBattleResultsSoundEnv", 
    "collectBattleResultsSubPresenters", 
    "collectFunRandomSubMode", 
    "collectModeAssetsPackConfigPath", 
    "registerBattleResultsMessageSubFormatter", 
    "registerBattleResultsSoundEnv", 
    "registerBattleResultsSubPresenter", 
    "registerFunRandomSubMode", 
    "registerModeAssetsPackConfigPath"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### fun_random.gui.shared.fun_system_factory.CollectEventsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "addListener", 
    "handleEvent", 
    "handlers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.shared.fun_system_factory.CollectEventsManager.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.shared.fun_system_factory.CollectEventsManager"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.shared.fun_system_factory.CollectEventsManager.handleEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.shared.fun_system_factory.CollectEventsManager"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.shared.fun_system_factory.CollectEventsManager.handlers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.shared.fun_system_factory.CollectEventsManager"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.shared.fun_system_factory.FunFactoryConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BATTLE_RESULTS_SOUND_ENV", 
    "BATTLE_RESULTS_SUB_FORMATTER", 
    "BATTLE_RESULTS_SUB_PRESENTER", 
    "MODE_ASSETS_PACK_CONFIG_PATH", 
    "SUB_MODE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### fun_random.gui.shared.fun_system_factory.collectBattleResultsMessageSubFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaGuiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration

### fun_random.gui.shared.fun_system_factory.collectBattleResultsSoundEnv

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaGuiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, User Interface, Platform and System Integration

### fun_random.gui.shared.fun_system_factory.collectBattleResultsSubPresenters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration

### fun_random.gui.shared.fun_system_factory.collectFunRandomSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (subModeImpl)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration

### fun_random.gui.shared.fun_system_factory.collectModeAssetsPackConfigPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (assetsPointer)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, File System and Packages, User Interface, Platform and System Integration

### fun_random.gui.shared.fun_system_factory.registerBattleResultsMessageSubFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaGuiType, battleResultsFormatterCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration

### fun_random.gui.shared.fun_system_factory.registerBattleResultsSoundEnv

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaGuiType, battleResultsSoundEnvCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, User Interface, Platform and System Integration

### fun_random.gui.shared.fun_system_factory.registerBattleResultsSubPresenter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (subModeImpl, subPresenterCls, viewCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration

### fun_random.gui.shared.fun_system_factory.registerFunRandomSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (subModeImpl, subMode)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration

### fun_random.gui.shared.fun_system_factory.registerModeAssetsPackConfigPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (assetsPointer, path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, File System and Packages, User Interface, Platform and System Integration

## Relationships

- fun_random.gui.shared.fun_system_factory.FunFactoryConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.shared.fun_system_factory.CollectEventsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.shared.fun_system_factory.CollectEventsManager - **DECLARES_METHOD** -> fun_random.gui.shared.fun_system_factory.CollectEventsManager.addListener (Runtime class dictionary)
- fun_random.gui.shared.fun_system_factory.CollectEventsManager - **DECLARES_PROPERTY** -> fun_random.gui.shared.fun_system_factory.CollectEventsManager.handlers (Runtime property descriptor)
- fun_random.gui.shared.fun_system_factory.CollectEventsManager - **DECLARES_METHOD** -> fun_random.gui.shared.fun_system_factory.CollectEventsManager.handleEvent (Runtime class dictionary)