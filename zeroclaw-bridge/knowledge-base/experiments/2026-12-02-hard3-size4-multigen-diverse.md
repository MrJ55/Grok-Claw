# Multi-Generation Size-4 Search under Diverse Regime (2026-12-02)

## Setup
- Regime: **diverse** (decay 0.16, success_boost 0.05, diversity genes)
- Failed-extension memory in the field
- Start state: two known size-3 solutions already present; size-4 open
- 5 generations, state carried forward

## Trajectory

| Gen | Size-4? | Failed-ext memory | Field hyps | Strong links | What happened |
|-----|---------|-------------------|------------|--------------|---------------|
| 1   | No      | 3                 | 10         | 0            | Extensions of (2,34,47) tried and failed; recorded |
| 2   | No      | 6                 | 14         | 0            | High-magnitude probes; more failures stored |
| 3   | No      | 7                 | 17         | 0            | Diversity pressure abandons over-committed (2,34,47) base; new branch (2,359) → new triple (2,359,482) |
| 4   | **Yes** | 7                 | 17         | 0            | 3362 completes all pair checks with (2,359,482) |
| 5   | Yes     | 7                 | 14         | 0            | Size-4 held; field remains open |

**VALID_SET found:** `2, 359, 482, 3362`

(Verification: 2+359=361=19², 2+482=484=22², 2+3362=3364=58², 359+482=841=29², 359+3362=3721=61², 482+3362=3844=62²)

## Key mechanisms that made size-4 possible
1. **Failed-extension memory** prevented wasted re-tries and freed capacity for new branches.
2. **Low success_boost / higher decay** avoided locking currents onto the first size-3 triple.
3. **Diversity pressure** allowed the tissue to abandon a non-extendable base (2,34,47) and open a new search branch (2,359,…).
4. **Open field** carried multiple partial sets and constraints across generations, expanding the effective multi-hop search light cone.

## Contrast with ordered (expected)
Under ordered dynamics the first size-3 would have been heavily reinforced; subsequent generations would likely keep trying to force a fourth number onto that same triple and fail, or only escape slowly. Here the diverse regime switched bases when evidence accumulated that the first triple was a dead-end for size 4.

## Conclusion
Multi-generation search under the diverse regime + failed-extension memory **did** produce a size-4 solution. The open field and refusal to lock onto the first partial success were essential.
