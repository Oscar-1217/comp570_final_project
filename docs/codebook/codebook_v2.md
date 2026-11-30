# Mark Carney News Coverage Annotation Codebook - v2.0

## 1. Overview

The goal of this annotation is to identify the main topics of news coverage about Mark Carney and determine whether the coverage presents him positively, negatively, or neutrally.

Based on the open coding of 200 articles, we propose six topic categories and three sentiment labels.

**Annotation task:** Assign exactly one primary topic (T1–T6) and one sentiment label (Positive, Negative, or Neutral) to each article.

**Note:** Topic and sentiment are annotated separately.

**Read both the title and description before assigning labels. Use only the provided information.**

## 2. Topic Definitions

### T1. International Trade & Economic Relations

**Definition:** Articles mainly discussing Canada's economic relationships with other countries.

**Inclusion:** Tariffs, trade disputes, trade negotiations and agreements, foreign market access, international investment, trade diversification, economic dependence on trading partners, and cross-border economic disputes.

**Exclusion:** Political or security-focused diplomatic relations (T2), domestic economic development (T3), and political disputes where trade is only background information (T4).

**Examples:**

Example 1:

- **Title:** Canada's Carney to travel to India, Australia and Japan to diversify trade
- **Description:** Canadian Prime Minister Mark Carney is traveling to India, Australia and Japan later this week and next.

Example 2:

- **Title:** Trade war shock: Tariffs push Canadian small businesses to the brink
- **Description:** The economic pain that Canadian Prime Minister Mark Carney warned would come from a trade war is now a harsh reality for some small businesses that export to the U.S.

**Boundary example:**

- **Title:** Canada advances Alberta pipeline to Pacific Coast to expand oil exports beyond the U.S.
- **Description:** TORONTO — Canada moved Thursday to advance a new pipeline from Alberta to the Pacific Coast as Prime Minister Mark Carney seeks to reduce the country’s dependence on the United States as its main oil customer, while trying to ease separatist tensions in the energy-rich province without abandoning environmental protections

Assign T3 because pipeline development is the main focus, even though export diversification is one of its objectives.

### T2. Foreign Affairs & National Security

**Definition:** Articles mainly discussing Canada's diplomatic relationships, international political role, defence, or national security.

**Inclusion:** Diplomatic engagement (including official ceremonial engagements), international alliances and institutions, multilateralism, international conflicts, peace efforts, military assistance, defence procurement, international law, and external threats to sovereignty.

**Exclusion:** International relations mainly concerning trade or investment (T1), civilian infrastructure and energy policy (T3), internal constitutional disputes (T4), and domestic crime or emergency response (T5).

**Examples:**

Example 1:

- **Title:** Carney heads to Paris as allies discuss security guarantees for Ukraine
- **Description:** Prime Minister Mark Carney is headed to Paris where he will meet with "coalition of the willing" partners to talk about specific security guarantees for Ukraine should there be a ceasefire and peace settlement with Russia.

Example 2:

- **Title:** Canada chooses Saab and Bombardier for early warning radar planes
- **Description:** Canada plans to buy early warning radar planes from Sweden’s Saab and Canada’s Bombardier, Prime Minister Mark Carney announced Wednesday.

**Boundary example:**

- **Title:** Australia and Canada sign a $1.75B deal to build long-range radar in Canada
- **Description:** Australia and Canada have signed a $1.75 billion export agreement to build an Australian-designed long-range radar system in Canada. Australian Defense Minister Richard Marles and Canadian Secretary of State (Defense Procurement) Stephen Fuhr on Monday signed the first phase of a pact to provide early warning radar coverage from the Canada-United States border into the Arctic. Canadian Prime Minister Mark Carney announced he’d chosen Australia’s radar system over comparable U.S. technology shortly after he came to power last year. Marles told reporters the deal adds a strategic dimension to the bilateral relationship.

Assign T2 because defence capability is the main focus, rather than international trade or industrial development.

### T3. Economy, Development & Environment

**Definition:** Articles mainly discussing Canada's domestic economy, public finances, industrial development, infrastructure, energy, or environment.

**Inclusion:** Taxation, budgets, public spending, government fees, affordability, domestic investment, employment, infrastructure, industrial development, energy markets, pipelines, climate policy, emissions, and research and innovation.

**Exclusion:** International trade and economic relations as the main focus (T1), defence procurement (T2), parliamentary processes or government survival (T4), and Indigenous rights or community concerns as the main focus (T5).

**Examples:**

Example 1:

- **Title:** Canada needs tax reform - relieving small business pain might be the first step
- **Description:** OTTAWA — One of Prime Minister Mark Carney's point people on the government's budget consultations says Ottawa plans to tackle long-awaited tax code reform "one bite at a time" and changes for small businesses are high on the priority list.

Example 2:

- **Title:** Days before Alberta's pipeline bid, Carney expects higher emissions
- **Description:** Alberta expects to reveal its bid for a new oil pipeline on Thursday. Mark Carney says emissions will be higher than previously envisioned.

**Boundary example:**

- **Title:** Liberals survive confidence vote as House passes budget implementation bill
- **Description:** The legislation enacts key measures proposed in the Liberals' 2025 federal budget, which passed a confidence vote for Prime Minister Mark Carney's government in November last year.

Assign T4 because the headline emphasizes the confidence vote and government survival rather than specific economic measures.

### T4. Domestic Politics, Governance & Leadership

**Definition:** Articles mainly discussing domestic political processes, government institutions, political authority, or Carney's leadership and public image.

**Inclusion:** Elections, political parties, parliamentary affairs, government formation, federal-provincial relations, constitutional disputes, national unity, public administration, political ethics, political accountability, overall leadership assessments, Carney's conduct and remarks, personal background, public recognition, and public appearances without a specific policy focus.

**Exclusion:** Political disagreement or criticism concerning a specific policy that remains the main focus (T1, T2, T3, or T5), foreign diplomatic engagement (T2), and crisis response (T5).

**Examples:**

Example 1:

- **Title:** Carney calls byelections in Quebec riding of Terrebonne, 2 Toronto ridings
- **Description:** Prime Minister Mark Carney has called byelections in the Toronto ridings of University-Rosedale and Scarborough Southwest and the Quebec riding of Terrebonne — races the Liberals will want to win to secure a thin majority government.

Example 2:

- **Title:** How did the prime minister perform in his first term?
- **Description:** Almost a year after Prime Minister Mark Carney’s win, Canadians appear to be evenly divided as to whether the nation is on the right track.

**Boundary example:**

- **Title:** Michael Higgins: Just how bad was this deal?
- **Description:** Mark Carney owes Canadian the full details of why he pulled out of trade agreement with Trump

Assign T1 because the criticism concerns a specific trade negotiation decision rather than Carney's overall leadership or governing performance.

### T5. Social Issues & Public Safety

**Definition:** Articles mainly discussing social policy, community concerns, public safety, or responses to emergencies.

**Inclusion:** Immigration, asylum, Indigenous rights and reconciliation, community concerns, official languages, cultural policy, discrimination, gun control, crime, policing, online safety, accidents, disasters, and crisis response.

**Exclusion:** Military conflict or external security threats (T2), economic and environmental development with secondary community concerns (T3), and institutional authority or political image as the main focus (T4).

**Examples:**

Example 1:

- **Title:** New First Nations water bill changes mention of 'right' to clean water access
- **Description:** OTTAWA — A new First Nations clean water bill set to be introduced by Prime Minister Mark Carney's government changes a provision in a previous bill that would have recognized First Nations have a human right to clean drinking water.

Example 2:

- **Title:** Carney suspends trip to Europe following B.C. school shooting
- **Description:** OTTAWA — Prime Minister Mark Carney is suspending travel to Halifax and Munich, Germany, following a deadly school shooting in British Columbia. Carney says in a statement he is devastated by the horrific shooting in Tumbler Ridge, B.C.

**Boundary example:**

- **Title:** Carney isn’t ruling out a Quebec-style immigration deal for Alberta
- **Description:** Prime Minister Mark Carney is not ruling out giving Alberta more authority over immigration along the lines of a deal Ottawa signed with Quebec in the early 1990s.

Assign T4 because the main issue is the division of governing authority between federal and provincial governments rather than immigration policy itself.

### T6. Other

**Definition:** Articles that do not fit T1–T5, have no clear relevance to Carney or his policies, or provide insufficient information to identify a primary topic.

**Inclusion:** Topics outside the existing categories, articles unrelated to Carney or his policies, and vague or incomplete text without an identifiable Carney-related topic.

**Exclusion:** Articles with a clear Carney-related topic covered by T1–T5, even if the text is short or multiple topics are mentioned.

**Examples:**

Example 1:

- **Title:** Prime Minister Carney says he has no confidence in FIFA president Infantino
- **Description:** TORONTO (AP) — Canadian Prime Minister Mark Carney said Wednesday he no longer has confidence in FIFA President Gianni Infantino, adding to growing pressure on the soccer leader after his abandoned plan to sell stakes in the World Cup sparked a g

Reason: Outside existing topic categories.

Example 2:

- **Title:** ‘Building a prosperous, modern Canada … won’t come without some immediate pain.’ Letters to the editor for Sept. 30
- **Description:** In today’s letters to the editor: National Day for Truth and Reconciliation; Mark Carney; unions and labour law; the Blue Jays

Reason: Insufficient information to identify the Carney-related topic.

**Boundary example:**

- **Title:** Carney says government has 'taken back control' of immigration
- **Description:** OTTAWA — Prime Minister Mark Carney says his government has "taken back control" of immigration. The prime minister made the remarks at a press conference in Red Deer, Alta.

Assign T5 because the topic is clearly identifiable despite the short description.

Do not assign T6 simply because an article is difficult to classify.

## 3. Topic Annotation Rules

- Assign exactly one topic based on the main focus of the title and description.
- Focus on the substantive issue rather than isolated keywords, event types, participants, settings, or background information.
- Classify meetings, speeches, and public appearances by their substantive focus. Assign T4 when the focus is Carney's conduct, communication, or public image without a specific policy issue; an international setting alone does not justify T2.
- Assign policy-specific praise or criticism to the relevant policy topic unless political accountability or overall leadership is the main focus.
- If an article covers multiple unrelated stories, focus on the one related to Carney.
- Assign T6 if no applicable topic or substantive Carney-related issue can be identified.

### Tie-breaking Rules

If an article covers multiple topics, apply the following rules in order:

1. **Main focus:** Select the topic that best describes the main event, issue, or claim.
2. **Detail:** Select the topic discussed in greater detail.
3. **Headline:** If topics remain equally prominent, select the topic emphasized in the headline, provided it is supported by the description.
4. **Fallback:** If ambiguity remains, apply the following priority order among the applicable topics:

   **T1 > T2 > T3 > T5 > T4**

The fallback order is provisional and may be revised based on annotation disagreements.

Flag ambiguous cases for later discussion.

## 4. Sentiment Annotation

**Definition:** We adopt target-oriented sentiment annotation, where the target is Mark Carney rather than the news event itself.

Sentiment can be expressed through:

- **Direct evaluation:** Evaluation of Carney himself, such as his leadership, competence, character, or performance.
- **Indirect evaluation:** Evaluation of Carney's actions, decisions, policies, or outcomes attributed to them.

### Positive

**Definition:** Coverage that presents Carney or his actions, decisions, policies, or their outcomes favourably.

**Inclusion:** Praise, support, approval, achievements, successful decisions, and beneficial outcomes attributed to Carney.

**Examples:**

Example 1:

- **Title:** PM Carney was right to draw a line in the sand
- **Description:** Former federal cabinet minister Marco Mendicino defends Prime Minister Mark Carney's decision to walk away from the Washington trade talks.

Assign Positive because the article supports Carney's policy decision.

Example 2:

- **Title:** Sheehan: Carney's speech shows he's 'righting the ship' for Canada
- **Description:** PM Mark Carney’s speech in Davos put Canada on the economic map for mid-size countries and shows what Canada can offer.

Assign Positive because the article attributes a favourable outcome to Carney's speech.

### Negative

**Definition:** Coverage that presents Carney or his actions, decisions, policies, or their outcomes unfavourably.

**Inclusion:** Criticism, disapproval, failures, shortcomings, doubts about competence, and harmful outcomes attributed to Carney.

**Examples:**

Example 1:

- **Title:** Michael Higgins: Just how bad was this deal?
- **Description:** Mark Carney owes Canadian the full details of why he pulled out of trade agreement with Trump

Assign Negative because the article questions Carney's transparency regarding his trade negotiation decision.

Example 2:

- **Title:** Ottawa’s bureaucrats aren’t buying what Mark Carney is selling: Ivison
- **Description:** It seems none of the outsiders Carney has brought in to run these organizations have any sense of how the public service works

Assign Negative because the article criticizes Carney's management decisions.

### Neutral

**Definition:** Coverage without a clear positive or negative evaluation of Carney or his actions, decisions, and policies.

**Inclusion:** Factual reporting, events without a clear evaluative connection to Carney, balanced positive and negative evaluations, and insufficient evidence to determine sentiment.

**Examples:**

Example 1:

- **Title:** Canada's Carney to travel to India, Australia and Japan to diversify trade
- **Description:** Canadian Prime Minister Mark Carney is traveling to India, Australia and Japan later this week and next.

Assign Neutral because the article reports Carney's travel plans without evaluating his performance.

Example 2:

- **Title:** Carney calls byelections in Quebec riding of Terrebonne, 2 Toronto ridings
- **Description:** Prime Minister Mark Carney has called byelections in the Toronto ridings of University-Rosedale and Scarborough Southwest and the Quebec riding of Terrebonne — races the Liberals will want to win to secure a thin majority government.

Assign Neutral because the article reports a political event without a clear evaluation of Carney.

### Sentiment Annotation Rules

- Focus on Carney and his actions, policies, decisions, or their outcomes, rather than the event itself.
- Consider evaluations expressed by both the article and quoted individuals.
- Count achievements, outcomes, or potential consequences only when clearly linked to Carney or his actions and presented favourably or unfavourably.
- Do not infer sentiment solely from party achievements, public attention, historical significance, or the absence of negative outcomes.
- Assign the dominant sentiment. Use Neutral if neither direction dominates or evidence is insufficient.

**Boundary example 1: Negative event vs. negative sentiment toward Carney**

- **Title:** Carney suspends trip to Europe following B.C. school shooting
- **Description:** OTTAWA — Prime Minister Mark Carney is suspending travel to Halifax and Munich, Germany, following a deadly school shooting in British Columbia. Carney says in a statement he is devastated by the horrific shooting in Tumbler Ridge, B.C.

Assign Neutral because the negative nature of the event does not imply a negative evaluation of Carney.

**Boundary example 2: Negative outcome without attribution to Carney**

- **Title:** Trade war shock: Tariffs push Canadian small businesses to the brink
- **Description:** The economic pain that Canadian Prime Minister Mark Carney warned would come from a trade war is now a harsh reality for some small businesses that export to the U.S.

Assign Neutral because the economic harm is attributed to the trade war rather than Carney or his policies.

**Boundary example 3: Mixed evaluations**

- **Title:** Poilievre calls Carney’s Davos speech ‘well-crafted,’ but says action must follow
- **Description:** Conservative Leader Pierre Poilievre offered some rare praise for the prime minister’s speech in Davos, Switzerland, earlier this week, calling it "well-crafted and eloquently delivered" — but in a six-page statement released Thursday, he also criticized Mark Carney’s record on reducing Canada's reliance on the United States.

Assign the dominant sentiment based on the emphasis of the title and description. If neither praise nor criticism clearly dominates, assign Neutral.

## 5. Annotation Procedure

1. Select one full topic name from the dropdown in the `topic` column and one sentiment label (Positive, Negative, or Neutral) in the `sentiment` column without modifying the original article data. T1–T6 are reference IDs used in this codebook; the spreadsheet stores the full topic names.
2. Two annotators independently annotate the same random sample of at least 150 articles for both topic and sentiment using Codebook V1.
3. Calculate Cohen's kappa separately for topic and sentiment before resolving disagreements.
4. Revise the codebook if necessary, e.g., when repeated disagreements arise from unclear definitions or when agreement is low.
5. If substantial revisions are made, conduct another independent annotation round and recalculate agreement.
6. A third team member resolves the remaining disagreements.
7. Update the codebook based on the disagreements identified during adjudication.
8. Use the final codebook to annotate the remaining articles and review earlier annotations affected by any changes.

All codebook versions, original annotations, agreement scores, and adjudicated labels will be preserved.
