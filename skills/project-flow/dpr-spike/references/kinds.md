# Kinds of questions

Read at step 3, and again at step 5 for the experiment. A question of two kinds takes the row of its riskiest claim.

| Kind | Example | Yes, no | What proves it |
|---|---|---|---|
| Capability | Can this API refund part of a payment? | it does what is needed · it does not | a call to the real service in its test mode; the response is the evidence |
| Choice | Which of three libraries fits? | the name of the option · none passes | must-have criteria first, then the same small example on each option left |
| Limit | Does the query hold at a million rows? | the number is within the threshold · beyond it | a measurement on data like the real one in size and shape |
| Quality | Can a model sort such texts well enough? Can such videos be made at this level? | the share that passes reaches the threshold · it does not | a set of examples, each judged by a rule written before the run |
| Cost | What will it cost a month? | the number is within the budget · beyond it | today's price list times a measured use |

## What to watch

- **Capability.** Documentation says what should work; only a call shows it. Test the awkward case, not the first example of the docs. Check the limits of the plan the project will really use: quotas, regions, access that needs an approval.
- **Choice.** Must-haves are yes or no and come first; what is left is compared on two to four criteria that matter here. Also: last release, open serious issues, licence, the cost of leaving it. The user's preferences in the profile count.
- **Limit.** Record the machine, the versions, the size and the shape of the data. Warm up, run at least five times, give the median and the worst. A local machine is not the server: say which way it errs.
- **Quality.** Ten to thirty examples, the hard ones included. Examples used to tune the prompt or the settings do not count for the verdict. Give the number passed of the total and show two or three failures. The user judges what a rule cannot. Whether an audience wants it is a question of `/dpr-hunch`; its tone and look are not judged here.
- **Cost.** Three cases, low, likely and high, with the assumption that moves the result most. The price with its link and date; free tiers and minimum charges included.
