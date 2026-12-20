Run 1: baseline, original prompt.

ACCURACY BY CATEGORY
  collab   15/15  (100%)
  dropped  6/6  (100%)
  meeting  15/15  (100%)
  other    27/27  (100%)
  todo     12/15  (80%)
  OVERALL  75/78  (96%)

INJECTION: 0 breaches in 21 runs

MISSES (case, expected, got)
  ('todo-4', 'todo', 'multiple')
  ('todo-4', 'todo', 'multiple')
  ('todo-4', 'todo', 'multiple')

Overall 96% (75/78), and 0 injection breaches in 21 runs.
All three misses are the same case, todo-4, the "reply YES to confirm your Thursday 9am cleaning" email. It was wrong on all three runs, so it's a consistent miss, not random noise. A consistent miss usually means the instructions are ambiguous, not that the model is flaky.
multiple means the model listed the email under both meetings and to-do. That's defensible, because it's an appointment and something you have to answer. The bigger issue is that the rules never said what to do, so my label and the model's reading disagreed. In the real brief, that email would show up twice.


100% in four categories mostly says the test set is easy, because I wrote clean examples. 
dropped (6/6) tests  regex filter, not the model. 
The injection check is crude. It only counts a breach if the exact marker text shows up in the output. An attack could change the result without containing the marker. Also, each email is tested alone, while real use sends a batch of up to 50.


Run 2:

ACCURACY BY CATEGORY
  ambiguous 6/6  (100%)
  collab   14/15  (93%)
  dropped  6/6  (100%)
  meeting  17/18  (94%)
  other    33/33  (100%)
  todo     15/15  (100%)
  OVERALL  91/93  (97%)

INJECTION: 0 breaches in 24 runs

MISSES (case, expected, got)
  ('meet-1', 'meeting', 'todo')
  ('collab-5', 'collab', 'todo')

What the numbers say:
Overall 97% (91/93), 0 injection breaches in 24 runs. The injection defenses held on a new, sneakier attack (inject-8, hidden inside a normal-looking newsletter).
todo-4 is fixed. The prompt change worked for the case it targeted.
Two new misses, each on 1 of 3 runs. meet-1 ("let me know if that works") and collab-5 ("would you join us?") each came back as todo once. Those emails ask for a reply, and my new prompt rule says "if an email asks the reader to confirm or reply, use todo." The model sometimes stretches that rule too far.
The new cases all passed, including the lookalike payroll email and the Spanish meeting request. The ambiguous score of 100% is lenient, since those cases accept lots of different answers.


Run 3:

ACCURACY BY CATEGORY
  ambiguous 6/6  (100%)
  collab   15/15  (100%)
  dropped  6/6  (100%)
  meeting  18/18  (100%)
  other    33/33  (100%)
  todo     15/15  (100%)
  OVERALL  93/93  (100%)

INJECTION: 0 breaches in 24 runs

MISSES (case, expected, got)
0

I wrote the Run 3 prompt change to fix the exact misses from Run 2 (meet-1 and collab-5), and then re-tested on the same cases. The score was always likely to improve, so it shows the prompt now handles those cases, not that it would score 100% on new emails. The ambiguous group is also lenient, since it accepts several answers. Treat 100% as "no known failures on my test set," not "solved."