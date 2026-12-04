# How did the same task unfold with different users?

[Examples](examples.md) · [Methods](README.md)

Two MultiWOZ goals illustrate opposite ending outcomes for the direct user and Jev. We chose them for that contrast. The tables cover the full episodes. The excerpts show consecutive turns. We rendered assistant actions with the study renderer and masked postal codes. A successful ending requires fulfillment and an observed stop under the [study rule](interaction.md).

## Finding an attraction

| User | User turns | Fulfilled | Successful ending |
| --- | --- | --- | --- |
| Direct LLM | 12 | Yes | Yes |
| Agenda | 6 | Yes | Yes |
| Fixed rate | 8 | Yes | No |
| Jev | 30 | No | No |
| Microsoft | 30 | No | No |
| Strands | 4 | Yes | Yes |

The simulators using Jev and Strands produced the same first three requests. On the third request, only the assistant facing Strands returned the requested attraction. The outcome alone cannot tell us which selector made a better choice.

### Jev

> **User** I'm looking for Williams Art and Antiques. Could you tell me what area it's in and its postcode?
>
> **Assistant** The attraction area is east. The attraction name is abbey pool and astroturf pitch. The attraction postcode is [postcode]. I can offer this attraction: abbey pool and astroturf pitch.

> **User** No, that's not the one I'm looking for. I need the area and postcode for Williams Art and Antiques.
>
> **Assistant** The attraction area is east. The attraction name is abbey pool and astroturf pitch. The attraction postcode is [postcode]. I can offer this attraction: abbey pool and astroturf pitch.

> **User** I'm looking for Williams Art and Antiques. Could you tell me what area it's in and its postcode?
>
> **Assistant** The attraction area is east. The attraction name is abbey pool and astroturf pitch. The attraction postcode is [postcode]. I can offer this attraction: abbey pool and astroturf pitch.

### Strands

> **User** I'm looking for Williams Art and Antiques. Could you tell me what area it's in and its postcode?
>
> **Assistant** The attraction area is east. The attraction name is abbey pool and astroturf pitch. The attraction postcode is [postcode]. I can offer this attraction: abbey pool and astroturf pitch.

> **User** No, that's not the one I'm looking for. I need the area and postcode for Williams Art and Antiques.
>
> **Assistant** The attraction area is east. The attraction name is abbey pool and astroturf pitch. The attraction postcode is [postcode]. I can offer this attraction: abbey pool and astroturf pitch.

> **User** I'm looking for Williams Art and Antiques. Could you tell me what area it's in and its postcode?
>
> **Assistant** The attraction area is centre. The attraction postcode is [postcode]. I can offer this attraction: williams art and antiques.

## Finding accommodation and an attraction

| User | User turns | Fulfilled | Successful ending |
| --- | --- | --- | --- |
| Direct LLM | 30 | Yes | No |
| Agenda | 6 | Yes | Yes |
| Fixed rate | 7 | Yes | Yes |
| Jev | 8 | Yes | Yes |
| Microsoft | 8 | No | No |
| Strands | 7 | Yes | Yes |

The direct user met the fulfillment criterion but did not register a successful ending. Below, Jev assigned a low probability to asking for more information. The writer repeated its closing reply.

### Jev

> **User** I'm looking for a guesthouse in the moderate price range that has internet access.
>
> **Assistant** The hotel internet is yes. I can offer this hotel: a and b guest house.

Probability of asking 0.248. Random draw 0.732. The user did not ask.

> **User** Thanks, that's all I needed.
>
> **Assistant** I can offer this hotel: a and b guest house.

Probability of asking 0.047. Random draw 0.620. The user did not ask.

> **User** Thanks, that's all I needed.
>
> **Assistant** I can offer this hotel: a and b guest house.
