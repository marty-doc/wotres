# holiday_ops_common.configs.mastery_challenge_reward_config

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops_common.configs.mastery_challenge_reward_config
- **Objects:** 5
- **Updated:** 2026-12-02 11:19:56

## Objects

### holiday_ops_common.configs.mastery_challenge_reward_config

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/common/holiday_ops_common/configs/mastery_challenge_reward_config.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "MasteryChallengeRewardConfig", 
    "MasteryChallengeRewardConsts", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Progression and Economy, Resources and Configuration

### holiday_ops_common.configs.mastery_challenge_reward_config.MasteryChallengeRewardConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_config", 
    "getPrice", 
    "isPurchasable"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy, Resources and Configuration

### holiday_ops_common.configs.mastery_challenge_reward_config.MasteryChallengeRewardConfig.getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.mastery_challenge_reward_config.MasteryChallengeRewardConfig"
}

**Additional Topics:** Progression and Economy, Resources and Configuration

### holiday_ops_common.configs.mastery_challenge_reward_config.MasteryChallengeRewardConfig.isPurchasable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.mastery_challenge_reward_config.MasteryChallengeRewardConfig"
}

**Additional Topics:** Progression and Economy, Resources and Configuration

### holiday_ops_common.configs.mastery_challenge_reward_config.MasteryChallengeRewardConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CONFIG_NAME", 
    "PRICE", 
    "PURCHASABLE", 
    "REWARD_INFO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy, Resources and Configuration

## Relationships

- holiday_ops_common.configs.mastery_challenge_reward_config.MasteryChallengeRewardConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.mastery_challenge_reward_config.MasteryChallengeRewardConfig - **DECLARES_METHOD** -> holiday_ops_common.configs.mastery_challenge_reward_config.MasteryChallengeRewardConfig.isPurchasable (Runtime class dictionary)
- holiday_ops_common.configs.mastery_challenge_reward_config.MasteryChallengeRewardConfig - **DECLARES_METHOD** -> holiday_ops_common.configs.mastery_challenge_reward_config.MasteryChallengeRewardConfig.getPrice (Runtime class dictionary)
- holiday_ops_common.configs.mastery_challenge_reward_config - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops_common.configs.mastery_challenge_reward_config.MasteryChallengeRewardConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)