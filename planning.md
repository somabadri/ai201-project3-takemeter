# Community: What community did you choose and why? Why is this community a good fit for a classification task — what makes the discourse varied enough to be interesting?

I chose the r/HIMYM subreddit. There is a mixture of hot takes, analysis and reactions within the subreddit making it a good fit for the classification task.


# Labels: What are your 2–4 labels? Define each in a complete sentence. Include 2 example posts per label.

*analysis* — the post makes a structured argument backed by details in an episode, historical context, or references interview by cast or directors. Evidence is specific and verifiable.

ex1:
```
Mind = Blown. The HIMYM finale makes total sense if you realize Ted is the real-life "Jed Mosley"
You guys, I just watched the finale, and it hit me why many hate the ending. We’ve been looking at the How I Met Your Mother ending all wrong.

Everyone hates how Barney got ruined and how Ted just ran back to Robin. But the ending isn't a case of bad writing. It’s the ultimate payoff to a theory staring us right in the face: Ted is an unreliable narrator who completely exaggerated the entire 9-year story.

Remember The Wedding Bride? Ted was furious because Tony wrote a movie that turned him into an absurd, cartoonish villain named "Jed Mosley."

Well, guess what? Ted did the exact same thing to Barney.

Think about it logically:

The Assassination of Barney Stinson: Ted paints Barney as an absolute sociopath. The Playbook? Selling a woman for a watch? If Barney actually did those things, Marshall (a literal judge) and Lily would have banned him from the group. Ted needs his kids to see Barney as a cartoonish, unstable womanizer. Why? To justify divorcing Robin and make it okay for Ted to swoop in later.

The Deification of Tracy: Yeah, it's a word I found on the internet to describe Tracy. Tracy is written as an impossibly perfect, flawless saint. She plays the bass, loves driving gloves, and magically fixes everyone’s lives. Why? Because she’s a tragic memory. Ted builds her up as a beautiful, angelic detour so his kids don't feel like she was just a placeholder for Robin.

The Cosmic Retelling of Robin: Ted makes his obsession with Robin look like "destiny." Making it rain? The locket? He exaggerates these events to trick his kids into thinking his boundary-crossing fixation was actually a cosmic love story.

The ultimate proof? The kids' reaction in the finale.

After listening to this grueling story, Penny and Luke literally say, "This isn't a story about Mom. You made us sit through this just because you want to date Aunt Robin".

Even his own kids caught onto the narrative manipulation! The entire 9-year story wasn't a tribute to their dead mother. It was an exaggerated, highly orchestrated pitch to get his children's blessing to go after Robin. Ted didn't just live the story; he pulled a total "Jed Mosley" on his own best friends. Everyone subconsciously identifies this and feels that they hate the ending cause it means it was exaggerated.

What do you guys think? Does this rewrite make the finale brilliant, or does it just make Ted an absolute villain? Let's discuss the Pros and Cons List as Ted would say!
```

ex2:
```
In the first episode of season 6 Ted is drinking beer labeled "Ozymandias". It is the name of a poem by Percy Bysshe Shelley the meain message of which is "people are remembered by what they leave behind".
The main plotline of season 6 for Ted is him fulfilling his dream of building a skyscraper in Manhattan, thus leaving something behind to remember him by.
```

*hot_take* — a bold, confident opinion stated without supporting evidence. The claim might be true, but the post asserts rather than argues.

ex1:
```
Rewatching himym for the 4th time. Realised the pilot was all about Marshal being gay lmao
```

ex2:
```
I’m going to preface this by saying that Lily was wrong for keeping the program a secret. But Marshall seemed terrified of her finding success. She was only going to be gone for 3 months, and he treated it like she was going to become too happy and end up leaving him. Him pulling out an ultimatum of “leave this temporary program in your dream field or we’re done” is very controlling behavior that was entirely rooted in insecurity.
```

*reaction* — an immediate emotional response to a specific event in an episode or plot point. Little to no argument — the post is expressing a feeling in the moment.

ex1:
```
Marshall and Lily breakup should’ve been more intense and heated imo!
I hated when they got back together so quickly it literally only lasted a couple episodes.I wanted them to sabotage each other and turn it into a rivalry where they compete for who won the breakup by dating other people and making each other jealous. I wanted Marshall to be more mad at Lily and didnt want them to get back together until at least season 3 finale where lets say something bad happens to Marshall or Lily and they are in the hospital together reminiscing all the good times they had together and they realize they are still in love with each other and then they get back together right then and there. I just wish it was an actual bigger deal other than just having it for a couple episodes
```
ex2:
```
Ted deserved someone he could talk about fancy stuff with. The fancy guests should have been his friends for a while, not replacing the gang of course but just to have somewhere he could talk about architecture and his other interests. Let Ted date Melissa for a while then they part on good terms and Ted keeps hanging out with those people.
```

# Hard edge cases: What type of post will be genuinely ambiguous between two labels? How will you handle it when you encounter it during annotation?
There are going to be posts that are reaction to certain details in the show but then dive into an analysis, it's import that those are categorized as analysis.


# Data collection plan: Where will you collect examples? How many per label? What will you do if a label is underrepresented after 200 examples?
I will collect samples from the reddit, five of each. I would revaluate my labels. 

# Evaluation metrics: Which metrics will you use to evaluate your model and why are those the right ones for this specific task? (Accuracy alone is not enough — explain what else you need and why.)
I would look at accuracy, but I would also evaluate false positives and false negatives. I would try to find a patten in which the classifier fails.


# Definition of success: What performance would make this classifier genuinely useful? What would you accept as "good enough" for deployment in a real community tool?
I think if it's right 80% of the time it would be good enough for deployment. The use case is something like labeling the reddit posts automatically. If it's incorrect then a human can point that to the tool.

#  AI Tool Plan
## Label stress-testing
### analysis
```
The Slap Bet is the most carefully constructed running gag in sitcom history

People treat the Slap Bet as pure comedy, but the writers seeded it with remarkable discipline. Every slap is deployed at a moment of peak emotional tension — Slap #4 lands on Thanksgiving, recontextualizing the holiday as a recurring site of chaos for Marshall and Barney's friendship. The gap between slaps also grows longer as the show progresses, which mirrors how the gang's conflicts become more emotionally serious in later seasons. The writers essentially built a pressure valve: audiences know a slap is coming, but never when. That anticipatory dread is a textbook Chekhov's Gun — except it fires five times.
```
```
The "45 Days" speech in S2 is foreshadowing Tracy's death, not just a breakup pep talk

When Ted tells Marshall he needs "45 days" to get over a relationship per year together, most people take it at face value. But consider the math the show quietly sets up: Ted and Tracy are together roughly 11 years before she dies. That's ~495 days of grief. The show then skips forward and Ted is telling this story to his kids in 2030 — approximately 6 years after Tracy's death in 2024. 6 years is ~2,190 days. The story itself becomes the grieving process. Ted isn't just remembering Tracy; he's finishing his 495 days out loud, in front of his kids.
```


### hot_take
```
Stella leaving Ted at the altar was the best thing that ever happened to him and he didn't deserve the sympathy he got

He proposed to someone he'd been dating for two months and was shocked it didn't work out. The altar scene is played as this huge tragedy but Ted manufactured that situation entirely. Stella owed him nothing.
```

```
Robin Scherbatsky is the best-written character on the show and it's not close

Everyone says Lily or Marshall but Robin is the only one whose flaws are never softened for audience comfort. She's emotionally avoidant, career-obsessed, and makes genuinely selfish choices — and the show never fully redeems her into a warm person. That's brave writing. She stays herself.
```

### reaction
```
I cannot believe they wasted Tracy's entire arc on ONE season

We waited NINE YEARS to meet this woman. Nine. And when she finally shows up she's stuck in the background of a 22-episode wedding weekend while the show wraps up everyone else's storylines. I wanted episodes of Ted and Tracy just being happy and weird together. I wanted to watch them fall in love in real time. Instead we got a montage. A MONTAGE.
```

```
The way Barney's divorce is handled in the finale genuinely made me feel nothing and that's devastating

They built Barney and Robin's relationship for YEARS. The proposal episode is one of the best in the whole series. And then they split it up in the first ten minutes of the finale with zero weight, zero conversation, zero closure. I would have respected the writers more if they just... didn't get married at all. Don't give me something real and then take it away offscreen.
```

## Annotation assistance
I will provide Claude with 10 examples of labeled posts per label and then ask it label the rest. I will create a column on the side to indicate whether it was AI labeled or not.


## Failure analysis
I will ask Claude to identify patterns within the failed classifications. 