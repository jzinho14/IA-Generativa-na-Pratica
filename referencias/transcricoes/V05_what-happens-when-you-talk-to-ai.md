# What happens when you talk to AI?

- ID: V05
- Link: https://www.youtube.com/watch?v=j1Vk6Y-23CY
- Canal: Claude
- Publicado em: 2026-08-05
- Duração: 5 min

## Descrição

An AI model writes one word at a time, but it doesn't think one word at a time. Jane from Anthropic’s user experience team breaks down the prediction process behind every AI output, and how to better interpret the responses you get back.

Have a question? Let us know in the comments.

Learn more at Claude Academy: http://academy.claude.com

Chapters
0:00 What happens when you talk to AI?
1:07 How AI training works
2:32 How the model thinks
3:37 Four habits for better results

## Transcrição

### Capítulo 1: What happens when you talk to AI?

[0:00] When you send a message to an AI, there's a moment where it appears to be "thinking". But what's actually happening? Is it reading the entire internet?
[0:08] Is it copying answers from a database? Is it just a fancier search engine?
[0:13] I'm Jane, and I work on user experience here at Anthropic, the company that makes Claude. Here's what's actually going on.
[0:20] AI models like Claude work by prediction.
[0:23] When you send a message, the model reads that message, and draws on everything it learned during training to write back a response a little bit at a time.
[0:31] You'll see it appear word by word, and each one is chosen based on everything that came before it.
[0:36] Here's what surprises most people: the model writes one word at a time, but it doesn't think one word at a time. We'll come back to that in a moment.
[0:46] You've likely seen something like this before.
[0:48] When your phone's keyboard suggests "been" after you type "how have you," that's prediction, too. The keyboard has learned which words tend to follow which.
[0:57] But there's a key distinction here: your simple predictive keyboard is only looking at the last two or three words.
[1:03] It has no idea what you're trying to say or where the sentence is going. An AI model goes much further than this.

### Capítulo 2: How AI training works

[1:09] It's been trained on an enormous amount of text and other kinds of information– this is known as training data.
[1:16] And when an AI model predicts, it isn't just looking at the last two or three words the way your keyboard does.
[1:21] What it's actually doing turns out to be much deeper, and we'll see exactly how in a moment.
[1:26] Long before you ever talked to it, the model went through billions of rounds of the same exercise:
[1:33] see some text, guess the next word, see how close it got, adjust slightly, go again.
[1:41] Later, in a second stage called fine-tuning, the model's full answers are rated– sometimes by people, sometimes against a written set of guidelines–
[1:50] and the model is nudged toward answers that are more useful and less likely to mislead or cause harm.
[1:57] Both processes contribute to a model's generative capabilities.
[2:02] All of that takes place up to a certain date, called the training cutoff, after which the model doesn't reliably know
[2:08] about facts or information without leaning on other tools such as internet search.
[2:14] While the model can search the internet to access information beyond the cutoff (if the tool has search available) you can't assume the model has done a web search to craft its response.
[2:24] To be sure, you can ask it to, and when it does, it will typically share sources that you can review to confirm the output's accuracy.

### Capítulo 3: How the model thinks

[2:32] Now back to how the model thinks.
[2:34] "Predict the next word" sounds almost mechanical– like the model is just reacting one word, then the next, then the next.
[2:40] But to predict the next word well, you can't just look at the last few words.
[2:44] You have to work out where the sentence is going, what the paragraph is arguing, what a good answer would actually be.
[2:49] The model takes into account everything that came before– your uploaded documents, memory, system prompt, your prompts, your conversation history– before outputting the next word or even syllable.
[2:59] And then that whole process repeats for the next one, and so on, until the response is done. So why should you care about any of this?
[3:07] Because when you understand that an AI model is a prediction system, you are able to work with it and interpret its outputs much better.
[3:14] The fact that it can write you something that's never existed before makes sense once you remember it's generating, not just pulling answers from somewhere.
[3:22] The fact that it sometimes states something false with total confidence? Same reason.
[3:27] It's producing what a good answer would look like, and usually that lines up with reality. Occasionally it doesn't– which is why your judgment still matters.
[3:36] Knowing all that, a few habits that can get you better results: One: Give it context to work with.

### Capítulo 4: Four habits for better results

[3:42] Tell it who you are, what you're working on, and what a good result looks like. All of that becomes part of the pattern. Two: Remember the cutoff.
[3:50] The model's knowledge stops at a certain date– so for anything recent, like prices or the news, it could be out of date unless the tool tells you it searched the web.
[3:58] Three: Ask for options.
[4:00] Because it's generating– not retrieving information– there's no single stored answer. So ask for a few versions of the draft or have it try again in a different tone.
[4:08] We encourage you to explore. Four: And above all, double-check the AI's outputs.
[4:14] A confident tone or a polished-looking result is just how the output comes out– it isn't proof that the output is accurate or done well.
[4:21] Consider the stakes of your question and double-check facts if wrong information would cause an issue. So that's the basic shape of how AI works.
[4:29] Every time you send a message, you're handing it the start of a pattern, and it completes that pattern based on everything it learned in training.
[4:36] Different models will likely complete that pattern in different ways, so it's worth experimenting to see what works for you.
[4:42] We'll keep sharing our research on this topic on Anthropic's blog.
