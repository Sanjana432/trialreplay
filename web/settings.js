export default {
  "controls": [
    {
      "name": "fixture",
      "label": "Benchmark sample",
      "value": "consistent",
      "options": [
        [
          "consistent",
          "Consistent improvement"
        ],
        [
          "mixed",
          "Mixed results"
        ]
      ]
    },
    {
      "name": "mode",
      "label": "Sensitivity check",
      "value": "all",
      "options": [
        [
          "all",
          "Use all blocks"
        ],
        [
          "drop",
          "Exclude largest absolute change"
        ]
      ]
    }
  ],
  "view": "split",
  "chart": "bars",
  "download": "paired-trial"
};
