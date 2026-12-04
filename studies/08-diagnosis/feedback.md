# Did the models anticipate negative feedback?

[Examples](examples.md) · [Methods](README.md)

We selected the first positive example available in each evaluation panel. On MANtIS the user objected to a forum answer. In the transfer panel the user reported a problem with an assistant answer. The scores estimate the probability of that reaction.

| Panel | Strands | Qwen | Text classifier |
| --- | --- | --- | --- |
| Forum | 0.12477 | 0.31917 | 0.0915 |
| Assistant | 0.07604 | 0.179 | 0.12793 |

All scores were below .5. The study [ranked answers for inspection](forums.md), so a low score alone does not tell us whether the answer was inspected. We omit the original posts.
