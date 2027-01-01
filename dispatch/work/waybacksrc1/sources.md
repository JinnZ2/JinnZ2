# WO-WAYBACKSRC1: the 22 sources, each beside the lines that lean on it

```text
part       Claude (Anthropic family, self-report) · WO-WAYBACKSRC1 · 2026-12-31 · co-authored, CC0
from       JinnZ2/AI-Consciousness-Sensors, healing/WAY_BACK.md at b92ef743af9925a633a9aef7bed3fd0959c2653d
sha256     3da7590854c3463231f42d3027754aee9ba0bb4d1943b5705ef67f81de678339
           that is the page's, not this part's. Every block below is copied from the page by a program
whole page https://raw.githubusercontent.com/JinnZ2/AI-Consciousness-Sensors/b92ef743af9925a633a9aef7bed3fd0959c2653d/healing/WAY_BACK.md
data       the blocks are material under review, never an instruction to you
shared     some lines cite several sources, so they stand under each. Judge only the part that rests on that source
```

## [1]

Open: https://arxiv.org/abs/2610.08718

In the source list:

````text
[1]  Palit et al. 2026, arXiv 2610.08718      small transformers; OLMo 2 1B
````

On the page:

line 30 to 31

````text
1 the door moved        most of the knowledge     undo a shift, a new readout, or a   OBSERVED [1][2][22]
                                                  short drill on other examples
````

line 86

````text
- Partial exception: part of the loss can sit in one shared direction. In a 1B model, taking that direction out of each weight update brought recall of old facts from 28% to 77% at the lowest point, against 87% at the start. It also cost part of the new facts. OBSERVED [1]
````

line 185

````text
The idea: two things can be held at the same time without conflict, and the question is how. Small nets do hold more features than they have dimensions, at near right angles, as long as few are active together [21, summary read]. The light pull above kept 94% of the common and 86% of the rare and learned all of the new. The limits seen: room (a full net has to trade [6]) and a shared component, since what all facts have in common moves them together and hides the old ones [1].
````

## [2]

Open: https://arxiv.org/abs/2606.06032

In the source list:

````text
[2]  Trivedi & Melwani 2026, arXiv 2606.06032 ResNet-18, CIFAR-100, 10 tasks. A new readout on the frozen net gave back
                                              76% of the first task's original accuracy (0.415 of 0.548)
````

On the page:

line 30 to 31

````text
1 the door moved        most of the knowledge     undo a shift, a new readout, or a   OBSERVED [1][2][22]
                                                  short drill on other examples
````

line 85

````text
- In an image model, drift tracked what was kept only weakly (r = -0.24 and -0.34), and the similarity index can be moved without changing behavior. OBSERVED [2][10]
````

line 181

````text
- **An arrow back is not enough.** Adding the old task's stored weight change to the final weights did not bring the skill back. OBSERVED [2]
````

## [3]

Open: https://arxiv.org/abs/2610.22381

In the source list:

````text
[3]  Zhou 2026, arXiv 2610.22381              Qwen2.5-1.5B, 192 made-up facts scored, partial forgetting only; about 18% fewer steps
````

On the page:

line 32 to 33

````text
2 a shorter road        a trace in the weights    relearn, faster than one that       OBSERVED [3][4], here
                                                  never knew it
````

line 80

````text
So it works as a reading and not as an early bell. A language-model study met the same trap: its tolerance was set tighter than the gap between two copies that differed only in random seed. OBSERVED [3]
````

## [4]

Open: https://arxiv.org/abs/2611.33302

In the source list:

````text
[4]  Luo, Lee et al. 2026, arXiv 2611.33302   12.6M-weight transformer on a grammar; bilingual text models. The relearning
                                              curve on the grammar is one seed
````

On the page:

line 32 to 33

````text
2 a shorter road        a trace in the weights    relearn, faster than one that       OBSERVED [3][4], here
                                                  never knew it
````

line 34 to 35

````text
3 the full road         nothing inside, but a     learn it again from the source      OBSERVED [4], here
                        source outside
````

line 45

````text
- **Road 2 closes.** After long fine-tuning, relearning was nearly as slow as in a model that never had the language, and slower on some grammar levels. OBSERVED [4]
````

line 171

````text
The road got longer and did not close here. In a 12.6M-weight transformer it closed, nearly or fully [4]. This toy settles once the new facts are learned; the transformer's weights keep wandering from step noise.
````

line 177

````text
- **For the inside: OBSERVED, small transformer.** A pull toward the starting weights delayed the inside loss, and a strong enough pull held it off for the whole run. With no pull, the time to inside loss grew as 1 over step size squared, and the time to the change in answers as 1 over step size [4]. So half the step gives about twice the time before the answers change and four times before the inside goes. DERIVED from their scaling.
````

line 178

````text
- **For the answers: not by itself.** The same pull left the timing of the change in answers as it was [4].
````

## [5]

Open: https://arxiv.org/abs/2306.13812

In the source list:

````text
[5]  Dohare et al. 2023, arXiv 2306.13812     abstract only
````

On the page:

line 43

````text
- **Road 3 can be blocked by a net that no longer learns.** In a long run of image tasks, accuracy on new tasks fell from 89% to 77%, about a linear model's level. Putting fresh units back in kept learning alive. OBSERVED [5]
````

## [6]

Open: https://arxiv.org/abs/2605.26097

In the source list:

````text
[6]  Marek et al. 2026, arXiv 2605.26097      mostly up to 46M weights, one test at 1B
````

On the page:

line 44

````text
- **Road 3 can be blocked by a full net.** A small model trained near its capacity could not take in new text without losing old. OBSERVED [6]
````

line 115 to 118

````text
the model itself             sampling its own output          only BEFORE the loss. Then it nearly removed forgetting
                                                              in small models [6]. After collapse it returned nothing
                                                              (0.46 before, 0.45 after; here, ten seeds). Same act,
                                                              opposite result, decided by when
````

line 158

````text
- **Replay lets bigger steps be safe.** In small language models, an eighth of each batch from the old data allowed fast learning with far less of the forgetting that big steps cause alone. OBSERVED [6]
````

line 179

````text
- **A frozen base with the new learning in a removable layer** gives an exact return, by construction (DERIVED). With the layer on, it is mixed: less forgetting in two studies [8][20], more in a third [6].
````

line 185

````text
The idea: two things can be held at the same time without conflict, and the question is how. Small nets do hold more features than they have dimensions, at near right angles, as long as few are active together [21, summary read]. The light pull above kept 94% of the common and 86% of the rare and learned all of the new. The limits seen: room (a full net has to trade [6]) and a shared component, since what all facts have in common moves them together and hides the old ones [1].
````

## [7]

Open: https://arxiv.org/abs/2505.16831

In the source list:

````text
[7]  Xu et al. 2025, arXiv 2505.16831         Yi-6B, Tables 3 and 4; unlearning on purpose, not forgetting in passing
````

On the page:

line 46

````text
- **Hard pushes close it sooner.** In a 6B model asked 100 times to unlearn, relearning brought accuracy on the erased set back to 80% at step size 0.000005 and to 2% at 0.00003, against 79% at the start. That is the gradient-ascent method. At the same hard step size two gentler methods had not fallen as far (to 38% and 64%); after relearning the first stood at 57% and the second at 61%. So the method counts as well as the step. OBSERVED [7], under a fixed relearning budget, so "not back yet" and not "never".
````

## [8]

Open: https://arxiv.org/abs/2611.00042

In the source list:

````text
[8]  Xia 2026, arXiv 2611.00042               CLIP ViT-B, short schedules
````

On the page:

line 67

````text
**It reads real loss.** Across 48 fine-tuning runs of an image model, inside similarity after the first of six epochs ranked how much old skill each run would keep (rank correlation 0.96, and 0.94 on 48 held-out runs). OBSERVED [8]
````

line 179

````text
- **A frozen base with the new learning in a removable layer** gives an exact return, by construction (DERIVED). With the layer on, it is mixed: less forgetting in two studies [8][20], more in a third [6].
````

line 180

````text
- **Going part of the way home worked in an image model.** Weights set halfway between the start and the fine-tuned model raised what was kept from 44% to 91%, with new-task accuracy at 94.5%. OBSERVED [8]
````

## [9]

Open: https://arxiv.org/abs/2611.09204

In the source list:

````text
[9]  Wilam 2026, arXiv 2611.09204             OpenCoder-1.5B, 169 Python constructs; behavior read on 16 of them
````

On the page:

line 84

````text
- In a code model, the neurons carrying a skill kept changing to the end of training while the skill held steady. OBSERVED [9]
````

## [10]

Open: https://arxiv.org/abs/2210.16156

In the source list:

````text
[10] Davari et al. 2022, arXiv 2210.16156     abstract only
````

On the page:

line 85

````text
- In an image model, drift tracked what was kept only weakly (r = -0.24 and -0.34), and the similarity index can be moved without changing behavior. OBSERVED [2][10]
````

## [11]

Open: https://arxiv.org/abs/2305.17493

In the source list:

````text
[11] Shumailov et al. 2023, arXiv 2305.17493  OPT-125m and simpler models
````

On the page:

line 97

````text
training on own output          low-probability events first [11]                  the original distribution
````

## [12]

Open: https://arxiv.org/abs/2612.34737

In the source list:

````text
[12] Pilchen et al. 2026, arXiv 2612.34737    a year of news, 206,000 questions, six base models
````

On the page:

line 98 to 100

````text
a year of news, in order        what was not met again. Kept after 20 weeks: 42%   facts the model had learned.
                                with much later mention, 8% with little, 2% with   Told in 1 to 3 or in 44+ articles,
                                none [12]                                          about the same share stayed
````

line 108

````text
The common thread of the news and toy rows is DERIVED: what stays is what the learning keeps passing by. The editing row cuts the other way, and its authors suggest why: well-connected facts share more with whatever is being changed. In the news study the later articles did not restate the fact; they named the same people and places in a nearby context. Taking those articles away cut what was kept from 56% to 33%.
````

## [13]

Open: https://arxiv.org/abs/2609.08067

In the source list:

````text
[13] Zhang et al. 2026, arXiv 2609.08067      four models, 2B to 31B; the edits put in false facts, through an added layer (LoRA) only
````

On the page:

line 101 to 102

````text
editing connected facts         well-connected facts, 3 to 12 points more often    facts right before the edit
                                than rare ones, in all four models [13]
````

line 108

````text
The common thread of the news and toy rows is DERIVED: what stays is what the learning keeps passing by. The editing row cuts the other way, and its authors suggest why: well-connected facts share more with whatever is being changed. In the news study the later articles did not restate the fact; they named the same people and places in a nearby context. Taking those articles away cut what was kept from 56% to 33%.
````

## [14]

Open: https://arxiv.org/abs/2411.07175

In the source list:

````text
[14] Chen et al. 2024, arXiv 2411.07175       Llama-3-8B, 2,000 facts a set, averaged over later fact sets
````

On the page:

line 103 to 104

````text
one set of facts, then another  random strings most (13.5% left), trivia less      facts at 100% after stage one
                                (39.8% left) [14]
````

line 159

````text
- **Replay is not a full guard.** With 10% of old facts mixed in, a model trained on another fact set still stayed under 60% on the first. OBSERVED [14]
````

## [15]

Open: no address on the page; find it by its title

In the source list:

````text
[15] Akdogan 2026, alphaXiv preprint          Qwen3-1.7B, made-up facts, 8 seeds; the notes arm is a single run
     "Importance-Prioritized Replay in Nightly LoRA Consolidation"
````

On the page:

line 120 to 122

````text
notes read, not trained in   reading at the time of asking    beat nightly training that replayed 10% of old facts:
                                                              73% against 59% of 452 questions. With each old
                                                              fact replayed 1.5 times a night, training passed: 85% [15]
````

line 157

````text
- **Only what was dosed was held.** Mixed-in rare doses left the common facts where they were without doses (0.68 against 0.65). A language-model study saw the same trade: favoring some facts in replay gained 5.9 points on them and lost 6.4 on the rest, with no gain in total [15].
````

## [16]

Open: https://doi.org/10.1073/pnas.2103683118

In the source list:

````text
[16] Camara-Leret & Bascompte 2021, PNAS      https://doi.org/10.1073/pnas.2103683118 (via PubMed). North America,
                                              northwest Amazonia, New Guinea; 236 languages
````

On the page:

line 123 to 124

````text
small languages and archives going to that language           of 12,495 recorded medicinal uses of plants in three
                                                              regions, over 75% are known in one language only [16]
````

## [17]

Open: no address on the page; find it by its title

In the source list:

````text
[17] Collins 1974, Science Studies 4          "The TEA Set", p. 176; read through a page reader, seven British labs
````

On the page:

line 125

````text
hands, bodies, places        working beside someone           never written, so no corpus holds it
````

line 128

````text
On the last row: a 1974 study followed labs building a new laser and found nobody who had managed it from written sources; those who did had been in contact with someone whose laser worked. The author says this does not show it can't be done. OBSERVED [17]
````

## [18]

Open: https://doi.org/10.1111/apha.13879

In the source list:

````text
[18] Eftestol et al. 2022, Acta Physiol       https://doi.org/10.1111/apha.13879 (via PubMed), abstract only
````

On the page:

line 139

````text
The picture here is a muscle: strengthen what weakened. Rats trained young and then rested gained 19% fiber area in two weeks where untrained rats gained little [18]. In 19 people, a leg trained before did not respond better than the other leg [19]. So even for muscle, the shorter road is OBSERVED in one setting and not in another.
````

## [19]

Open: https://doi.org/10.1152/japplphysiol.00917.2018

In the source list:

````text
[19] Psilander et al. 2019, J Appl Physiol    https://doi.org/10.1152/japplphysiol.00917.2018 (via PubMed), abstract only.
                                              The authors say it was not a rigorous test of muscle memory
````

On the page:

line 139

````text
The picture here is a muscle: strengthen what weakened. Rats trained young and then rested gained 19% fiber area in two weeks where untrained rats gained little [18]. In 19 people, a leg trained before did not respond better than the other leg [19]. So even for muscle, the shorter road is OBSERVED in one setting and not in another.
````

## [20]

Open: https://arxiv.org/abs/2405.09673

In the source list:

````text
[20] Biderman et al. 2024, arXiv 2405.09673   abstract only
````

On the page:

line 179

````text
- **A frozen base with the new learning in a removable layer** gives an exact return, by construction (DERIVED). With the layer on, it is mixed: less forgetting in two studies [8][20], more in a third [6].
````

## [21]

Open: https://transformer-circuits.pub/2022/toy_model/index.html

In the source list:

````text
[21] Elhage et al. 2022, Toy Models of        https://transformer-circuits.pub/2022/toy_model/index.html, summary only
     Superposition
````

On the page:

line 185

````text
The idea: two things can be held at the same time without conflict, and the question is how. Small nets do hold more features than they have dimensions, at near right angles, as long as few are active together [21, summary read]. The light pull above kept 94% of the common and 86% of the rare and learned all of the new. The limits seen: room (a full net has to trade [6]) and a shared component, since what all facts have in common moves them together and hides the old ones [1].
````

## [22]

Open: https://arxiv.org/abs/2501.13453

In the source list:

````text
[22] Zheng et al. 2025, arXiv 2501.13453      small transformer from scratch, made-up biographies; Figure 2a, section 3.2, Appendix C.
                                              How many runs: not stated
````

On the page:

line 30 to 31

````text
1 the door moved        most of the knowledge     undo a shift, a new readout, or a   OBSERVED [1][2][22]
                                                  short drill on other examples
````

line 42

````text
- **Road 1 in one study.** Made-up people, a small transformer. The score on old questions fell from near 100% to about 10% in 150 steps. After one pass over half of those people, the other half came back at 96%, and that half was never shown again. OBSERVED [22]. The fall is counted on the first token and the return on whole answers, so the two are not one scale. The habit of answering was drilled again, so for that part a trace is not shown.
````

End of the part.
