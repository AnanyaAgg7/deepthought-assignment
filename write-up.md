# Reflection Tree Design – Daily Reflection Agent

## 1. Objective

The goal of this assignment is to design a deterministic reflection system that helps users analyze their day through structured thinking rather than free-form conversation. The system avoids ambiguity by using predefined options and predictable branching.

---

## 2. Design Philosophy

The reflection tree is built on the idea that meaningful self-reflection comes from structured prompts rather than open-ended questions. Each node is designed to:
- Be clear and specific
- Offer distinct, non-overlapping options
- Lead to a predictable next step

The system ensures that the same inputs always produce the same outputs, making it deterministic and auditable.

---

## 3. Psychological Framework

The tree is based on three core psychological axes:

### Axis 1: Locus of Control (Victim vs Agent)
This axis evaluates whether the user perceives events as happening to them or as something they influenced.

- High (Agent): User recognizes their role in outcomes  
- Low (Victim): User attributes outcomes to external factors  

---

### Axis 2: Orientation (Contribution vs Entitlement)
This axis explores whether the user focused on contributing value or expecting rewards.

- High (Contribution): User actively contributed beyond expectations  
- Low (Entitlement): User focused on what they deserved or lacked  

---

### Axis 3: Radius of Concern (Self vs Others)
This axis measures whether the user’s thinking was self-centered or extended to others.

- High (Others): User considered team, customers, or broader impact  
- Low (Self): User focused mainly on personal tasks or feelings  

---

## 4. Tree Structure

The tree follows a strict sequence:

Start → Axis 1 → Axis 2 → Axis 3 → Summary → End

Each axis contains:
- At least 2 questions
- Branching based on user choices
- Reflection nodes to reinforce insights

This ensures depth while maintaining clarity.

---

## 5. Deterministic Design

The system enforces determinism through:
- Fixed options (no free-text input)
- Predefined next nodes using `next_map`
- No randomness or AI calls at runtime

This guarantees:
- Repeatability
- Transparency
- Debuggability

---

## 6. Reflection Strategy

Each reflection node is designed to:
- Highlight patterns without judging
- Encourage awareness rather than guilt
- Provide subtle guidance instead of direct advice

The tone is neutral and observational.

---

## 7. Trade-offs

- Limited flexibility due to fixed options  
- Reduced personalization compared to AI chat systems  
- Requires careful design to ensure options feel natural  

However, these trade-offs are necessary to maintain determinism and clarity.

---

## 8. Future Improvements

With more time, I would:
- Add deeper branching for nuanced scenarios  
- Customize summaries based on full path taken  
- Introduce scoring signals for richer insights  
- Improve phrasing using real user testing  

---

## 9. Conclusion

This system demonstrates how structured thinking can be encoded into a deterministic tree. Instead of generating responses dynamically, intelligence is embedded in the design of the questions and branches.

The result is a predictable, auditable, and meaningful reflection experience.