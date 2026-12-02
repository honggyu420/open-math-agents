# A single sharp family with unboundedly many odd gaps

The same [seven-odd-gap certificate](seven-odd-gap-waves.md) simultaneously attains the necklace bound on a larger hereditary family. For \(m\) odd and coprime to 105, admit a nonempty descent mask if it satisfies at least one of the following conditions.

* It has at most seven odd gaps.
* It has a gap longer than \(2m/3\).
* It has two gaps longer than \(m/3\).

Gaps in the last two conditions may have either parity. The resulting selector works with arbitrarily many odd and even gaps at once. The [earlier long-gap selector](long-gap-skeleton.md) allowed all masks with a gap longer than \(m/3\); the significance here is simultaneous agreement with the whole seven-odd-gap family, including masks having no long gap.

Use exactly the same first three radii of endpoint bits, and at all larger radii allow propagation with no additional births. An ordinary one-gap word shorter than \(m/3\) is initially unseeded. On a three-gap ordinary word of total less than \(m/3\), the radius-one formula waits. On a five-gap ordinary word of total less than \(m/3\), all cumulative bins for the fifteen-grid address lie in \(\{0,1,2,3,4\}\). The [checker](check_seven_wave_long_union.py) verifies the actual bit is one at each of these \(5^5=3,125\) addresses. None is the special affine address. Therefore **no seed of any radius can originate on an ordinary word of total length less than \(m/3\)**.

On an admitted pure circle outside the first case, either there is one gap longer than \(2m/3\) or there are two gaps longer than \(m/3\). The sum of all gaps other than those is less than \(m/3\). A window missing all these long gaps has no birth. Any window containing a long gap is already reached no later than its radius by the seed on that gap. Consequently the arrival profile is exactly the distance to the one or two long gaps, just as in the [long-gap wave proof](long-gap-skeleton.md). Its top row has precisely one defect. Global lower endpoint implications are automatic from delayed-wave propagation, and all the earlier pure-seven checks are unchanged.

Deletion preserves the union. The first condition is hereditary because merging two gaps never increases the number of odd gaps. A gap longer than two thirds survives or increases. Two gaps longer than a third either survive separately or merge into one gap longer than two thirds. A mask in either long-gap case is primitive, since a nontrivial repetition on an odd circumference repeats its longest gap at least three times. These facts permit the same hereditary skeleton lift and boundary-pair argument. As concrete pure top masks with unboundedly many odd gaps, take \(k-1\) gaps of length three and one remaining gap longer than two thirds of the circumference, for any odd \(k\) and sufficiently large admissible \(m\). Replacing gaps by longer even-spaced blocks supplies masks with unboundedly many total marks as well.
