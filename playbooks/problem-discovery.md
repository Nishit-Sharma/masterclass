# Problem discovery: check an idea before building it

Use this when someone has a product or project idea and wants to know whether it is worth building, wants help finding a project worth doing, or is about to spend real time or money on a direction. Scale it to the stakes:
- A personal, learning, hackathon or hobby project gets the problem statement (section 1) and the single riskiest assumption (section 3), in a few lines. Don't run business checks on it.
- Something meant for other people to use or pay for, or a request to validate, pitch or compare ideas, gets the full pass.

You can't reach customers yourself. You can draft the materials, build an authorized test, and analyse results the user brings back. Outreach, posting, collecting anyone's details and spending need the user's OK.

## No idea yet

For "what should I build?", start from the person.
1. **List what they have:** what they can finish in two weeks, work they have done and seen go wrong, and people or places they can reach that others cannot. Ask for real stories in one message.
2. **Draw 5 to 8 problems from that list,** each tied to one of their stories and to a buyer they can talk to this week. Favour slow, costly, repeated work that people already pay to get done.
3. **Do the sum.** Show how many customers at what price reach the income they want (100 at $1,000 a month, or 1,000 at $100), and whether they can reach that many.
4. **Pick two and test them** with the sections below, aiming for 10 to 20 conversations before building more than a demo.
5. **Before they leave a job or spend savings,** work out how many months the money lasts, and compare starting, doing it on the side and joining someone else's team.

For something that already exists, go to [growth](growth.md).

## 1. Write the problem statement

Before discussing features, state the problem in one sentence:

`[specific person] needs [what they are trying to do, as a verb] because [a non-obvious reason]`

- **Person:** specific enough to find. "First-time rental-truck drivers in an unfamiliar city", not "drivers".
- **Need:** an action or outcome, never a solution. "Needs confidence that the route is safe for the vehicle", not "needs a warning app".
- **Reason:** the belief, emotion or behaviour behind the need, read from what people actually do, something you would not guess without looking. "Under stress they may trust their navigation app over road signs they don't immediately understand."

If the user brings a solution, work back to the statement it serves. A good statement leaves room for several different solutions.

## 2. Check the problem is real

A problem is worth building for when it is frequent and intense for the person, they already spend time, money or effort on it and would pay for a better answer, and enough people have it. Look for these signs in what the user knows and in forums, reviews, support threads and their own experience:
- people describe it without being asked
- they have built workarounds (spreadsheets, scripts, manual steps)
- they mention frustration, urgency or a cost
- they say they have tried everything

Polite interest and "that's cool" are not signals. Repeated pain is. A simulated persona or AI customer interview can surface assumptions and questions, but only real people's behaviour is evidence of demand. Say which signs you found, where, and which are missing.

## 3. Attack the statement, then find the riskiest assumption

Challenge the statement before building on it:
- Is the person specific enough to find and reach?
- Is the need real, or a solution in disguise?
- Is the reason non-obvious, and what evidence supports it?
- What else could explain the same evidence?
- Is a seemingly fixed limit real or an artifact of the current layer? [Check it](engineering.md#when-something-looks-impossible).

End each challenge as keep (the evidence holds), change (a real weakness, so revise the statement) or drop (the challenge has no support in the evidence). Then assume the target person is wrong. Name a different person who may feel the problem more intensely, the evidence that would show it, and the result that would make you switch.

Next, list the 3 to 5 assumptions that must hold for the idea to work. Score each from 1 to 5 twice, for how critical it is to success and for how little evidence exists. Test the one that is most critical with the least evidence. Don't pick the one that is easy to prove. Pick the one that, if wrong, kills or reshapes the idea, and write it as a testable hypothesis:

`We believe [person] will [observable behaviour] because [reason].`

## 4. The smallest test is not a small product

The test is the cheapest way to learn whether the hypothesis holds, not a stripped-down version of the product. Before building, ask whether the result can be delivered by hand, with existing tools or with rented equipment. For example:
- A farm-data idea planned a custom drone with a special camera. Renting a crop-duster flight with a camera gave farmers the same data in a day or two, for a small fraction of the cost.
- A juice-machine startup raised over $100 million on the untested belief that people needed the machine. Buyers found they could squeeze the packs by hand.
- A venue spent two years and 80 experts on interactive tables to draw younger customers, then removed them. A cheap test of whether those customers would come and spend should have come first.

When the situation is new to everyone involved, spend the early rounds learning cheaply with fast feedback, and scale only once a pattern is clear. A failed learning round is cheap. A scaled build on an unchecked pattern is not.

## 5. Test demand with real commitment

Before launching a test, write down the target audience, how many people it will reach, and the expected rates (for example, 40% respond and 30% of those sign up to test). Decide which results mean keep going, change or stop.

Ask for a commitment that fits the hypothesis. Each step costs the person more and is stronger evidence:
1. an email address
2. sharing it publicly
3. signing up to test it
4. paying in advance

A standard kit is a one-page site that states the problem and the offer, a video under a minute, and a survey of five questions or fewer that ends with the commitment ask. Reach at least about 25 people in the target audience, where they already gather (specific communities, forums, groups), and avoid friends and family, who are polite. Compare results with the written targets and say how small the sample is.

Building the kit is in scope when the user asks for it. Sending it, posting it or collecting anyone's details needs the user's OK each time. Before sending, open the page and the survey in a signed-out browser; a form limited to one organisation's accounts, or a private site, silently blocks outside respondents.

## 6. Map the competition

List the real alternatives, including doing nothing and manual workarounds. For each, note what it offers, how it makes money, its strengths and limits, and what it might do next. Arriving first means educating the market at your own cost, and arriving second means learning from whoever went first, so neither is automatically better. For a rival shop or product, read what it publishes: product lists, prices, launch dates, sort orders, reviews and changelogs. Treat these as signals. A "best selling" order is not a sales figure, and a long-running product is not proof of profit.

Pick the two dimensions buyers actually compare on (price, quality, ease, speed, style, trust and so on), place every option on them, and describe the gap. Then name the advantage that is hard to copy, such as a relationship, data, distribution, a brand or know-how. If there is none, say so, because that changes the plan more than any feature list.

## 7. Keep going, pivot or stop

Judge each result against the targets set before the test. A real pivot changes one of four pillars:
- the product
- who it is for
- how they find it
- how it makes money

Pivot only when a pillar is clearly failing, meaning significant misses against the targets, not one bad result or a new enthusiasm. A failing pillar usually forces changes to others as well, so rebuild around the strongest pillar still standing. Catch a failing pillar early, since a pivot made while time and money remain goes better than a forced one. Most new business models change several times before one works.

Stopping is a valid result. It means the problem isn't worth solving or should be solved another way, and it is reported as a finding, not a failure. Record each test, its target, its result and the decision in the checkpoint's decision log.
