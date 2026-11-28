Title: Small decisions beside a talking bear
Date: 2026-11-28 12:05
Tags: decision models, local models, Familiar
Summary: What I learned from asking small models when a teddy bear should take another turn and which line of a journal is about to change.

I was playing hide-and-seek with a talking teddy bear when it promised to come looking for me and went quiet. The bear was still a prototype on my screen. It had a tool to set a wake timer, which is how it gets another turn while I'm hiding. It had finished speaking without setting one. We could have sat there a long time.

<figure>
  <img src="{attach}georgie-bear-and-laptop.jpg" alt="A plush bear holding a blanket sits beside a laptop. On screen, its cartoon counterpart holds a blue checked blanket." width="1320" height="910">
  <figcaption>Georgie Bear and the prototype running on my gaming laptop.</figcaption>
</figure>

I asked Claude Code to show the last few lines of conversation to a small decision model. *Should the bear have a timer running right now?* For the first version I just wanted the score on screen.

That's how I've been using decision models. I supply the evidence and the possible answers. The model returns a probability for each, and my code decides what to do with it. On that hide-and-seek turn, the two-billion-parameter model gave “yes” an 18% chance. The four-billion-parameter model gave it 85%. I ran the smaller one anyway. It fit beside Gemma, the bear's chat model, on my laptop's 16 GB GPU and answered in about 50 milliseconds. With the larger one I could hear the cost of swapping models in the silence between turns.

## Why I had a decision model on my gaming laptop

I'd been reading about Jev and decision models on Hacker News for a few months. I wanted to try one and figured I'd find a use for it eventually. What got me to fire up the gaming laptop was a [post from the Strands team about labeling tickets at Amazon](https://strandsagents.com/blog/amazon-saves-millions-replacing-sonnet-with-strands-decider/). They'd been asking Sonnet to read each ticket and pick from 20 labels. They gave that job to a small decision model and estimated a 98% drop in cost per ticket.

I had a problem of my own where I could check the answers. I have two lists of records with no common ID and years of hand-corrected matches. The day before the hide-and-seek game, Claude ran the local `d3:4b` model over 165 records. Given the available fields and one rule about which records could be paired, it got 163 right, at about a third of a second per record. My existing matcher got 153 and took about three milliseconds.

On the earlier names-only test, choosing from a list of candidates got 158 right. Asking “Do these two match?” separately for each candidate got 115 right and took eight times as long. Most of the errors were refusals to match. I’d thought I was asking the same question either way. [The matching runs](https://supersully007.github.io/familiar/2026-11-12-gaming-pc-decision-model-bear/#nov-11-1430-the-answer-key)

## The bear that wouldn't stop reading

Back in the bear, I had questions either side of a reply. Does the bear need a picture or something from its book to answer me? Afterward, did the bear actually do what it promised? I let that last check trigger an extra turn if the bear announced it was about to look around and then sat still.

<figure>
  <video controls playsinline preload="metadata" width="1128" height="834" poster="{attach}georgie-bear-first-demo-poster.jpg" aria-label="Georgie Bear’s first demo">
    <source src="{attach}georgie-bear-first-demo.mp4" type="video/mp4">
    <track kind="captions" src="{attach}georgie-bear-first-demo.vtt" srclang="en" label="English">
    <a href="{attach}georgie-bear-first-demo.mp4">Watch Georgie Bear’s first demo (MP4)</a>
  </video>
  <figcaption>The first demo I recorded. At 0:35 I hold something up and say “Actually, check this out.” The camera check scores that at 80%, above the 60% I’d set, so Georgie takes a picture. It recognizes the blue fidget toy. A few seconds later it says, “I remember you showing me this earlier.” I’d shown it the same toy in a previous conversation.</figcaption>
</figure>

Then I asked it to pause a story. “Of course, I will stop right here,” it said. The decision model gave that reply a **97%** score for stopping too early. The app gave the bear another turn and told it to go ahead. It went right back to reading.

“I will stop” fits the wording I'd given it about announcing something you're about to do. Adding waiting and pausing to the description of a complete reply brought that example down to 20%. Another evening the bear asked me a question and carried on before I could answer. That fix fits in a line of code. If the bear ends with a question mark, wait for me. [The prompts, scores, and replays](https://supersully007.github.io/familiar/2026-11-13-small-decisions-beside-the-big-model/#nov-12-1708-i-will-stop-right-here)

I also tried asking Gemma itself for a one-word answer and reading the probabilities of its first token. It did well on the bear's examples, though its scores were almost all 0% or 100%. With OpenAI's Luna Decisions interface I could send the conversation once and ask several questions about it. On 131 mostly hand-written bear examples, Luna got 131 right with the questions asked individually and 130 with them grouped. For a voice app, getting the camera and book decisions back in one round trip is a good reason to care. [The local and hosted comparisons](https://supersully007.github.io/familiar/2026-11-16-small-cloud-models-against-gemma-12b/#the-decisions-interface-answered-three-questions-in-the-time-of-one-and-appears-to-charge-for-three)

## Letting the journal show its guess

The bear grew into Familiar, an engine for a few voice assistants. I used decisions to filter what they remembered and to help a desk operator choose between answering from its notes and putting me through to Claude. My favorite use so far is a bullet journal that runs entirely on my Mac.

Take the request at the bottom of this test page. I've picked up the dry cleaning, and I want to remember that the cleaner closes at five. A local assistant called the Keeper can cross off the task and add the note, but it takes a while. In the meantime, a decision model guesses which parts of the page will change.

<figure>
  <img src="{attach}journal-pending-edit.png" alt="A test journal page highlights the open task “Pick up the dry cleaning.” A small pencil and three dots appear on an empty line below the day’s entries." width="540" height="760" loading="lazy">
  <figcaption>The highlight shows which task the model expects the Keeper to cross off. The pencil marks where it expects a new note.</figcaption>
</figure>

On a test page with nine entries and 36 invented things to say to it, the 4B model picked out all 27 expected changes, with one extra highlight. I tuned the wording and threshold on those same examples. The part I like is what happens when it guesses wrong. The bear interrupted my story. The journal briefly points at the wrong line. I started by putting a score on screen so I could watch the model work. Here, seeing which line it thinks I meant is useful in its own right. [The journal experiment](https://supersully007.github.io/familiar/2026-11-27-where-the-minute-went/#1018-something-is-coming)

Thanks to Adafruit and M. LeBlanc-Williams for [Robotic AI Bear using ChatGPT](https://learn.adafruit.com/robotic-ai-bear-using-chatgpt), the guide that got me interested in working with the bear.
