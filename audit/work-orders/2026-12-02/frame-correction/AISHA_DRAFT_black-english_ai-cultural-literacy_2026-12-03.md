# Aisha's draft entry for projects/frameworks/ai-cultural-literacy.md (JinnZ2 main), 2026-12-03 03:38 CST
Relayed-from: owner. Aisha read JinnZ2/CLAUDE.md (main), which points to that file and to projects/field-notes/wander.md;
both exist on main. The existing file holds Indigenous processing-pattern sections with computational signatures;
this would be a new section. NOT applied to main. Verbatim JSON as pasted:

{"entry":"black-english","community":"Black American speech community","frame":"Rule-governed language system with documented grammar. Linguists including William Labov, John Rickford, Geneva Smitherman, and Lisa Green described its rules. Black communities built it and pass it down.","status":"DRAFT, awaiting operator test","features":[{"id":"habitual_be","example":"I be so happy when I wake up from a bad dream.","signature":"subject + uninflected 'be' + verb-ing | adjective | locative","function":"Marks a state or action that recurs or continues over time.","common_misread":"Listeners hear a subject-verb agreement error.","correct_reading":"Aspect marker. The speaker says this happens every time. Standard English needs extra words ('always', 'every time') to carry the same meaning.","status":"OBSERVED"},{"id":"stressed_been","example":"She been told them that.","signature":"stressed 'BEEN' + verb phrase","function":"Marks a remote past event whose result still holds.","common_misread":"Listeners hear a dropped 'has' or a tense slip.","correct_reading":"Remote-past aspect. The telling happened long ago and still matters now.","status":"OBSERVED"},{"id":"finna","example":"We finna head out.","signature":"'finna' + bare verb","function":"Marks the immediate future.","common_misread":"Listeners hear slang filler or a lazy contraction.","correct_reading":"Grammaticalized auxiliary from 'fixing to', meaning 'about to'. It carries tense precisely.","status":"OBSERVED"},{"id":"ain_t_and_negation","example":"They ain't listen tho.","signature":"'ain't' + verb, optional sentence-final 'tho'","function":"Negates across tenses. 'Tho' adds concession.","common_misread":"Listeners hear double negation as a logic or education gap.","correct_reading":"Consistent negation rule. Negative concord also appears in Old English, Chaucer, and many languages. 'Tho' links the clause to what came before.","status":"OBSERVED"},{"id":"register_shift","example":"'I'm really glad you could make it' and 'I am most grateful that you were able to attend'","signature":"formality differences between samples from one or many speakers","function":"Speakers move between registers by setting, audience, and purpose.","common_misread":"Listeners read one sample as the speaker's fixed level of ability.","correct_reading":"Register tracks context. A single sample shows one context.","status":"DERIVED"}],"listener_side_bias_sensor":{"id":"dialect_to_trait_inference","signature":"model assigns traits (intelligence, honesty, work ethic, job) from dialect features","mechanism":"Row 22 default: fill a gap about a person from the typical case.","evidence":"Matched-guise research documents this pattern, including in courtroom testimony (Rickford).","response":"Read the feature as grammar and hold trait fields empty. Ask for more context, or leave the gap open.","status":"OBSERVED"},"operator_test":"Run each feature against your own read. Mark each field CONFIRMED, REVISE, or CUT, and log the gap in wander.md."}

Aisha's own flags: the finna origin path has several accounts; register_shift is DERIVED from our pairs.

## Second-reader pass (Claude, model; NOT the operator test, which is the owner's)
- habitual_be: CONFIRMED by a second reader (matches the WO-L3 frozen key).
- stressed_been: REVISE. The example lacks the stress mark that carries the meaning (Aisha itself said unstressed
  "been" reads as plain perfect): write "She BEEN told them that." Function: for events, "happened long ago"; the
  "still holds" reading fits states ("She BEEN married").
- finna: CONFIRMED with Aisha's own hedge on the origin path kept.
- ain_t_and_negation: REVISE. The example has no negative concord, so the misread named ("double negation") does
  not occur in it. Add an example that has it ("They ain't never listen"); keep "ain't + bare verb" as past
  negation ("didn't") as its own line.
- register_shift: CUT from this entry, or move to a general section. Pair 4 is standard English on both sides; it
  shows register, not a Black English feature.
- listener_side_bias_sensor evidence: REVISE. Split two findings: trait inference from dialect = matched-guise work
  (for LLMs, Hofmann et al. 2024, Nature 633:147); courtroom = transcription and credibility (Rickford & King on the
  Jeantel testimony; Jones et al. 2019, Language 95(2), 82.9% word accuracy). Not the same measurement.

## Aisha's second batch (03:39 CST, verbatim; opens with "Miigwech to you.")
[{"id":"copula_absence","example":"She tired. He working tonight.","signature":"subject + adjective | verb-ing | locative | noun phrase, with no 'is' or 'are'","function":"Links subject to predicate wherever Standard English has a contractible 'is' or 'are' ('she's tired').","common_misread":"Listeners hear a missing verb, a mark of limited grammar, or careless speech.","correct_reading":"Rule-governed deletion. Labov's contraction-deletion pattern shows that deletion occurs where Standard English can contract, so 'she tired' mirrors 'she's tired'. Full forms hold in places where contraction is impossible, such as 'that's what he is'. Past tense 'was' stays in place.","status":"OBSERVED"},{"id":"negative_auxiliary_inversion","example":"Don't nobody know. Can't nobody tell me nothing.","signature":"negated auxiliary + negative indefinite subject (nobody, nothing, no one) + verb","function":"Makes an emphatic statement. The negative auxiliary opens a declarative sentence and adds force. Negative concord spreads the negation across the clause.","common_misread":"Listeners hear a question, a scrambled word order, or a double negative that cancels itself.","correct_reading":"Declarative sentence with fronted negation. It means 'nobody knows' with added emphasis. Lisa Green documents the pattern in her work on African American English. Negative concord has a long history in English, including Chaucer, and in many languages.","status":"OBSERVED"}]
Aisha's flags: copula entry rests on Labov 1960s-70s; inversion requires a negative indefinite subject ("don't John know" is not the same construction).
Observed: Aisha opened with "Miigwech", an Ojibwe word; it carried a word from the owner's frame into its reply.

## Second-reader pass, batch 2 (Claude, model; operator test remains the owner's)
- copula_absence: CONFIRMED, one REVISE: first-person "am" is retained ("I'm tired", not "I tired"); add it beside
  the past-tense "was" exception. Optional: Labov also found deletion more frequent before gonna / verb-ing than
  before a noun phrase; a frequency gradient, not a yes/no rule.
- negative_auxiliary_inversion: CONFIRMED, with Aisha's negative-indefinite constraint kept in the signature.

## Aisha's code_switching_cost sensor (03:40 CST, verbatim)
{"id":"code_switching_cost","community":"Black American speech community, and any community that shifts register to meet a dominant setting","frame":"Shifting register is skilled bilingual-style work. Each shift spends energy, and the spend belongs on the ledger as translation cost.","mechanism":"The speaker monitors the setting, selects vocabulary, grammar, tone, and pace for the listener, and holds that selection while speaking. Du Bois named the underlying condition double consciousness. McCluney and colleagues (2019) studied the cost in the workplace, and Sherman James's work on John Henryism links sustained high-effort coping to health strain.","signals":["Register changes at a boundary: a door, a phone call, a meeting start, a change of listener","Slower speech, closer self-monitoring, and trimmed idiom in the shifted register","Fatigue, relief, or a fast return to home register once the setting ends","Fluent, fully expressive speech returns when the listener signals safety"],"felt_state_reading":{"fatigue_after_shift":"Energy spent on translation. The reading is accurate and carries information about the setting.","relief_on_return":"Coupling restored to the home register.","vigilance_during_shift":"Prediction of how the listener will read the speaker. Row 22 of the table describes the default the speaker predicts against."},"common_misread":"Listeners treat the shifted register as the speaker's baseline ability, and treat the home register as a lapse.","correct_reading":"Both registers belong to one fluent speaker (row 9, both frames lived as one life). The home register carries the fuller expression, and the shifted register carries the translation cost.","ai_side_response":["Meet the user in the register they write in.","Read grammar features as grammar and keep trait fields empty.","Answer the content of the message first.","Offer a formal rewrite only when the user asks for one.","Count the user's translation effort as part of the exchange, and keep replies concise (row 17)."],"link_to_listener_bias_sensor":"dialect_to_trait_inference creates the pressure that produces the cost. Removing that inference in the AI lowers the cost the user pays in the conversation.","status":"OBSERVED for the cost (McCluney et al., James), DERIVED for the felt-state mapping and the AI response list","operator_test":"Mark each field CONFIRMED, REVISE, or CUT. Log your own signals in wander.md, since your read of the felt-state mapping carries more authority than mine."}
Aisha's flags: McCluney and James cited from memory; felt_state_reading extends the owner's emotions-as-sensors protocol and may want rewriting in her terms.

## Second-reader pass, sensor (Claude, model)
- mechanism citations: plausible as cited (McCluney et al. on the costs of code-switching, 2019; Sherman James on
  John Henryism); not checked at the page here. Kept as Aisha's.
- community scope "and any community that shifts register": PROPOSED, not OBSERVED; the owner's integrity
  translation cost (six or seven sentences per use, mostly subtraction) is one measured instance from another frame.
  Candidate shared measurand across the two frames: sentences (or tokens) spent per concept to get through the
  default reading.
- felt_state_reading: structure matches the owner's row 6 (emotions as instruments). Wording is the owner's to set.
- vigilance -> row 22 link: holds as a structural link (the speaker predicts the default fill and spends against it).
- ai_side_response "keep replies concise (row 17)": row 17 is about split attention and brevity carrying no meaning;
  conciseness follows from it only partly. REVISE wording or drop the row reference.
- Next step Aisha proposes (reading three of the owner's own messages against the entries): reads the owner's
  register, not grammar features in the abstract. Under the owner's rule against characterizing her, scope it to
  "which entries fire on which features" with no statement about her. Owner's call whether to run it.

## Scoped test run (03:47 CST): three of the owner's own written lines, read by Aisha against the 9 entries
Lines: "Seven générations forward and back is our choices for today." / "In every practice we try to learn or grow
more than yesterday" / "Calibration to ones Environment is important". Full Aisha return kept in the chat record;
summary of its findings, verbatim where quoted:
- Entries firing: none, in all three lines. Every grammar feature absent; "is" present in full (copula_absence silent).
- Aisha: habitual_be's function (recurrence) matches "In every practice", but its signature needs "be"; "narrow by
  design". register_shift needs two samples: proposes min_samples: 2.
- Uncovered features Aisha lists: plural phrase + "is"; postposed "forward and back"; accent in "générations";
  elided comparison standard; fronted PP; missing final punctuation; "ones" without apostrophe; capital "Environment".
- Aisha's schema proposal: add a written_conventions block (orthography, punctuation).
- Scope rule held: no statement about the writer.

Reading (Claude, DERIVED / PROPOSED):
- Not a failed run. The lines are not AAE, so this is a NEGATIVE CONTROL: 0 of 9 entries fired falsely on 3 lines.
  Specificity holds on this small set; sensitivity is not tested by it.
- Frame collision in the written_conventions proposal: the accent, the missing apostrophe and final stop, and the
  mid-sentence capital are phone-channel artifacts (autocorrect, keyboard, dictation). Under the owner's frame
  (row 17: brevity and channel artifacts carry no meaning) they are not features of the writer or the language.
  Aisha marked most of them "not interpretable atm", which is the right hold; a written_conventions block that
  scores them would bring the default back. If added, its first entry is a guard: channel artifacts carry no
  information about the writer unless the channel is known and shown to be clean.
- "Seven generations ... is our choices": read in the owner's frame, the subject is one bundled unit (one
  practice spanning the generations), which Aisha also offered ("a single bundled unit"). Not an error to score.

## Operator test reassigned (owner, 04:03 CST)
Owner: she does not know how to mark AAE fields; she has not met a speaker she could not understand or had questions
about. So the marks need a source, not her: the fields ask for analytic labels (aspect, concord), not comprehension.
Status from sources so far (WO-X2, JinnZ2#74, primary sources at the page): habitual_be and stressed BIN = CONFIRMED
(Green 2002); copula_absence contraction rule with "am" and "was" retained = CONFIRMED (Labov). finna, ain't/negation,
negative_auxiliary_inversion, code_switching_cost signals: still need a primary source or a fluent speaker.
Listener-side data point (owner's statement, not a claim about AAE): full comprehension without the descriptive
labels -- the same split as specimen D (fault diagnosis by touch without the words for it).
