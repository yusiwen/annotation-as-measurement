"""aam — Annotation as Measurement.

Companion code to 《标注即测量 / Annotation as Measurement》.

Every function here exists because a chapter needed a number that could be
recomputed. Two rules hold across the package:

1. No third-party imports. A reader who has to resolve a dependency tree before
   the first chapter is a reader who stops, and a number you cannot recompute is
   a number you cannot check.
2. Nothing here decides what a *correct* label is. The code measures agreement,
   surfaces disagreement and refuses to accept a round. Correctness needs an
   anchor from outside the process; see ``aam.truth``.
"""

__version__ = "0.1.0"
