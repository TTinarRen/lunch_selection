# Prompt Test Summary

## 🎯 Purpose

Compare different prompt designs for lunch recommendations. Focus on output quality, stability, and alignment with user inputs.

---

## 📄 Prompt Index

| Filename                | Description                           |
| ----------------------- | ------------------------------------- |
| test_1_basic.txt        | Standard prompt (baseline)            |
| test_2_reasoning.txt    | Adds step-by-step reasoning           |
| test_3_short_result.txt | Enforces short, concise outputs       |
| test_4_bad_output.txt   | Intentionally vague, tests robustness |

---

## 🔍 Observations

### Prompt 1: Basic

* ✅ Easy for model to understand
* ⚠️ Some recommendations slightly off budget or ignored dietary preference

### Prompt 2: Reasoning Added

* ✅ Improved alignment with user mood and preferences
* ✅ Better variety of cuisines
* ❗️Output sometimes too verbose

### Prompt 3: Short Result

* ✅ Clear formatting
* ✅ Easier to read quickly
* ⚠️ Loss of detail in reasoning

### Prompt 4: Bad Input

* ❌ Output was inconsistent and poorly structured
* ❌ Recommendations not grounded in input info

---

## ✅ Takeaways

* Prompts with structured thinking yield more relevant and thoughtful responses
* Clear formatting instructions help maintain consistency
* Short prompts sacrifice control and accuracy

---

## 🚀 Next Experiments

* [ ] Prompt testing in multiple languages (e.g., 中文, Español)
* [ ] Multi-turn dialog prompts
* [ ] Adding memory/tool use to agent flow
* [ ] Auto-evaluation scoring (budget match, diet relevance, tone)
