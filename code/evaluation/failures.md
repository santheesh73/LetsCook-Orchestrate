# Failures on the 37 worked plans (R4)

Classes are hypotheses until a fix moves the column. Sorted by count; first failing stage named per row.

## citation (11 misses; first failing stage: write)

| case | column | ours | quoted difference |
|---|---|---|---|
| case_01 | worked-plan citation also cited by us (recall) | 12/13 | missing ab-test_01 |
| case_02 | worked-plan citation also cited by us (recall) | 25/26 | missing delivery_20 |
| case_09 | worked-plan citation also cited by us (recall) | 21/23 | missing ad_38, ad_40 |
| case_15 | worked-plan citation also cited by us (recall) | 20/21 | missing delivery_249 |
| case_17 | worked-plan citation also cited by us (recall) | 25/27 | missing ad_71, ad_73 |
| case_29 | worked-plan citation also cited by us (recall) | 20/21 | missing delivery_481 |
| case_30 | worked-plan citation also cited by us (recall) | 22/23 | missing ad_136 |
| case_32 | worked-plan citation also cited by us (recall) | 9/11 | missing ab-test_32, ad_101 |
| case_33 | worked-plan citation also cited by us (recall) | 6/8 | missing ad_91, delivery_736 |
| case_34 | worked-plan citation also cited by us (recall) | 6/8 | missing ad_13, video-segment_444 |
| case_35 | worked-plan citation also cited by us (recall) | 10/12 | missing ad_75, ad_76 |

## other: element label vocabulary (5 misses; first failing stage: write)

| case | column | ours | quoted difference |
|---|---|---|---|
| case_32 | creative element (exact label) | 0/1 | theirs ['cup count'] vs ours ['image'] |
| case_33 | creative element (exact label) | 0/1 | theirs ['delivery copy'] vs ours ['primary copy', 'peer-inspired idea'] |
| case_34 | creative element (exact label) | 0/1 | theirs ['opening shot'] vs ours ['video opening'] |
| case_636 | creative element (exact label) | 0/1 | theirs ['second sentence of the copy'] vs ours ['primary copy'] |
| case_637 | creative element (exact label) | 0/1 | theirs ['second sentence of the copy'] vs ours ['primary copy'] |

## other: creative entry added or omitted (2 misses; first failing stage: investigate)

| case | column | ours | quoted difference |
|---|---|---|---|
| case_30 | creative count | 0/1 | theirs ['primary copy'] vs ours ['testable sentence', 'primary copy'] |
| case_33 | creative count | 0/1 | theirs ['delivery copy'] vs ours ['primary copy', 'peer-inspired idea'] |

## pooling or isolation: varied-element wording (1 misses; first failing stage: decide)

| case | column | ours | quoted difference |
|---|---|---|---|
| case_32 | one varied element | 1/2 | see row |

## media: different copy line or timestamp cited (1 misses; first failing stage: investigate)

| case | column | ours | quoted difference |
|---|---|---|---|
| case_32 | creative reference (exact) | 0/1 | theirs ['cup count'] vs ours ['image'] |
