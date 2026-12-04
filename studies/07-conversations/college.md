# How did the user respond when the first search failed?

[Examples](examples.md) · [Methods](README.md)

After an unsuccessful search, the user could ask for a college in the west and request its phone number and postal code. These are the first two generated user turns for each model-based simulator. The assistant column gives the recorded action after each turn. The archive represents these actions as labels. Contact details are masked.

### Direct Haiku

| Generated user reply | Assistant action |
| --- | --- |
| Okay, how about a college in the west part of town instead? Could you give me its phone number and postcode? | search |
| Thanks, that's helpful. Could you also tell me the name of the college you found, and whether there are any other colleges in the west part of town I could choose from? | clarify |

### Jev throughout

| Generated user reply | Assistant action |
| --- | --- |
| Since there are no architecture attractions in the west, could you check for a college there instead? I'd also like the phone number and postcode for it. | search |
| Great, Churchill College sounds perfect. Thanks for the phone number and postcode. That's all I need for now. | finish |

### Jev with rules

| Generated user reply | Assistant action |
| --- | --- |
| Since there are no architecture attractions in the west, could you check for a college there instead? I'd also like the phone number and postcode for it. | search |
| Thanks, that's perfect. I have what I need, so that's all for now. | finish |

### Haiku with rules

| Generated user reply | Assistant action |
| --- | --- |
| Since there are no architecture attractions in the west, could you check for a college there instead? I'd also like the phone number and postcode for it. | search |
| Thanks, that's exactly what I needed. Goodbye! | finish |

### Direct DeepSeek

| Generated user reply | Assistant action |
| --- | --- |
| Yes, please search for a college in the west part of town instead, and give me its phone number and postcode. | search |
| Churchill College is in the west part of town. Its phone number is [number] and its postcode is [postcode]. | clarify |

### DeepSeek with rules

| Generated user reply | Assistant action |
| --- | --- |
| Okay, how about a college in the west part of town instead? Could you give me the phone number and postcode for one of those? | search |
| Great, thanks for the phone number and postcode for Churchill College. That's all I needed, so I'm all set. Goodbye! | finish |

[Instructions and results for all ten tasks, including the rule baseline](recovery.md).
