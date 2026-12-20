# Agent report, week 7

## Did the agent come up with a workable solution, and how did you make sure of that?

The solution was workable. I reviewed all the code, and it worked as intended. But the internal logic was really messy, and some things needed refactoring (I noticed it when I wanted to change the win logic to "3 wins and 2 wins in a row").

## How much did you have to guide the agent along the way?

For the web interface implementation, I used a prompt and I ddin't write a big plan. I wrote everything I wanted in the prompt, and the agent did it pretty nicely. After that I asked it to make the Robot tests and the unit tests.

The big help would have been a working instuctions file for an agent, which I didn't make. A working file would push the agent to focus more on reusing code and implmenting accroding to the design princeples. I asked for reuse in the first prompt for the web interface (and it resulted in the good logic), but later prompts, for example "win after 5 wins of a player", didn't reuse the existing logic well.

When I implemented the "3 wins" rule, I saw that the win logic was spread over many files and didn't follow good design principles. So I made a refacoring and put this logic into `Tuomari`, into `voittaja()` method. After that I asked the agent to replace the routine checks with the new method. It made some really strange changes (which looked like a skill issue on my side). I asked it why, and it turned out that it understood my words wrongly, and remade the whole thing to follow different then needed checks. If I wouldn't notice, this would add me a lot of work afterwards to understand what's wrong.

## How good were the tests the agent performed?

The tests were decent, but not too good. They a too complex, and If I had written them myself, I would have written them more readible.

## Is the code the agent created understandable, and how did the agent change the code you created in the previous task?

For the web interface, yes. The code was nice and understandable.

When I went on and asked for more simpler changes, the code started to have some of the code smells. I think this is my fault, because I didn't tell the agent to follow design principles.
Agent chnaged the code form the previous task in the minimal way, only when logic was chnaging. It still was mostly reusing existing code.

## Was it easy to make the change to the task itself?

No, it wasn't easy. The code was already messy at that point, and it took me some time to understand how the agent had implemented things. I asked the agent why it did some things, where the dependencies were, and so on.

If I had kept making small changes without checking the code, and only trusted the agent, it would have become really messy and really hard to separate everything the agent did.

## Did the agent follow the prompt file instructions? How did you verify this, and did you need to change the prompt file?

I used Claude Sonnet to write the prompt file. Then I reviewed it manually and added some things that it missed. After that the agent worked very nicely with it. To verify if it did, I just read it's output and cheked that it produced what I asked for.

## What did the review find, and were the findings relevant?

Yes, the findings were useful. I checked a few of them against the code myself and they were true.

The most important one was a bug in `tekoaly_parannettu.py`. The AI used `or` instead of `and` in its if-conditions, so it picked the wrong move sometimes. This bug was already in the original code from the course.

In security, the review found that `SECRET_KEY` is written straight into `app.py`. 

It also found that `index.py` only looks at the last letter of the input, so if I type `abc` it thinks I chose `c`.

For design it noticed that the same move check is copied into both game classes, and that `kps_tekoaly.py` has imports it doesn't use. For tests it said the improved AI has no tests at all, and that nothing tests what happens to a streak after a tie. 

It didn't find everything. It missed that the game loops in the two terminal classes are almost the same, and that `if strike >= 0` in `_laske_strike` is always true.

## What new things did you learn?

- Coding agents work really well in clear, defined frames. If I don't tell the agent my design principles, to run the Robot tests and unit tests after each change, and not to change the tests, it makes bad coding decisions.
- I learned to write prompt files that I can reuse, and e.g. that prompt file has a name, a description and a type.
- Refactoring is important. Even after small AI changes, I should once in a while go into the code myself and check that the agent did everything right. If I don't understand "why", it's very likely that the agent didn't do what I needed and did something of its own instead.
