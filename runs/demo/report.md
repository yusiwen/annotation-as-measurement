# aam demo report

```
== the round ==
  items 60  labels 6  coverage-hole items 7

== agreement, A vs B ==
  raw 0.870  [0.756, 0.936]  pairs 54 (dropped 6)
  cohen kappa 0.842   gwet AC1 0.845   alpha (A,B) 0.844   alpha (3 raters) 0.695
  per class: billing 0.834  refund 0.936  delivery 0.878  account 0.733  product 0.877  other 0.730

== blanks ==
  {'agreed': 47, 'label_vs_label': 7, 'blank_left': 0, 'blank_right': 6, 'both_blank': 0}
  abstentions: a {} uncoded 0; b {'uncovered': 6} uncoded 0; c {} uncoded 4

== disagreement triage ==
  label-vs-label 7  precedence candidates 5
  top pairs: ['account', 'other']x1  ['billing', 'delivery']x1  ['account', 'product']x1

== the kappa paradox, hand-built ==
  n 50  raw 0.900  kappa 0.474  AC1 0.893

== spans (order id) ==
  strict exact 0.750  {'exact': 45, 'near': 0, 'overlap': 13, 'none': 2}
  tol=1 exact 0.750  agrees 0.967  {'exact': 45, 'near': 13, 'overlap': 0, 'none': 2}

== aggregating ==
  raters {'a': 0.943, 'b': 0.906, 'c': 0.857}
  majority 1.000  ties 2  dawid-skene 0.962
  DS-estimated rater accuracy {'r0': 0.936, 'r1': 0.9, 'r2': 0.794}
  alarms: accuracy is exactly 1.000: the gold set is almost certainly a copy of the judged system's output

== how many to double-code ==
  245 items for a +/-0.05 interval (408.33% of this corpus)

== acceptance ==
  round-1 fails: ['no unexplained blanks']
  round-1-clean fails: []
```
