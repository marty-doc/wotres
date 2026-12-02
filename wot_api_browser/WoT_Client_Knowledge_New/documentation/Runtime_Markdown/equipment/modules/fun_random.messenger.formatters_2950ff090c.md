# fun_random.messenger.formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.messenger.formatters
- **Objects:** 4
- **Updated:** 2026-12-02 10:59:54

## Objects

### fun_random.messenger.formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/messenger/formatters/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "FunRandomBattleResultsSubFormatter", 
    "absolute_import", 
    "battle_results_formatters", 
    "loot_box_auto_open_subformatters", 
    "registerBattleResultsMessageSubFormatter", 
    "service_channel", 
    "token_quest_subformatters"
  ]
}

**Additional Topics:** Social Features and Communication

### fun_random.messenger.formatters.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Social Features and Communication

### fun_random.messenger.formatters.FunRandomBattleResultsSubFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.BattleResultsFormatter"
  ]
}

**Additional Topics:** Battle Logic, Social Features and Communication

### fun_random.messenger.formatters.registerBattleResultsMessageSubFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaGuiType, battleResultsFormatterCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Social Features and Communication

## Relationships

- fun_random.messenger.formatters - **IMPORTS** -> fun_random.messenger.formatters.service_channel (Runtime module namespace reference)
- fun_random.messenger.formatters - **IMPORTS** -> fun_random.messenger.formatters.loot_box_auto_open_subformatters (Runtime module namespace reference)
- fun_random.messenger.formatters - **IMPORTS** -> fun_random.messenger.formatters.battle_results_formatters (Runtime module namespace reference)
- fun_random.messenger.formatters.ARENA_GUI_TYPE - **INHERITS** -> constants.ARENA_GUI_TYPE (Runtime class __bases__)
- fun_random.messenger.formatters.ARENA_GUI_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.messenger.formatters.FunRandomBattleResultsSubFormatter - **INHERITS** -> messenger.formatters.service_channel.BattleResultsFormatter (Runtime class __bases__)
- fun_random.messenger.formatters - **IMPORTS** -> fun_random.messenger.formatters.token_quest_subformatters (Runtime module namespace reference)