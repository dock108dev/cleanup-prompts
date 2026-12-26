# Engineering review

Apply the [shared scope and preservation rules](playbook.md#scope-and-mode). Use the questions that could change this proposal, architecture decision, implementation or assignment. Keep advice, a plan or a prompt in the requested form.

## Start with a concrete case

What should someone be able to do? Find the first place today's behavior diverges. Use a specific input, state or trace and follow it to a consumer. For a new feature, identify the need and the constraint that matters. Separate observed evidence from assumptions and settled decisions.

Look for an existing capability, contract or shared implementation before adding a second rule. Compare the smallest viable change with the proposed approach against the same needs, risks and cost of reversal. What real volume, failure or support obligation justifies another layer, service or optimization at this stage? Prefer a cheap check that could overturn the recommendation.

## Test the consequential assumption

- For a disputed restriction, use the [authority check](ssot.md#establish-authority) and identify [which checkpoint it governs](playbook.md#verification-and-stopping). Show the consequence in one affected workflow and what must remain independent.
- Follow shared decisions through actual callers. If optional work can block primary work, [vary that work with the main inputs fixed](backend-db-cleanup.md#improve-performance-with-evidence). Include any required global safeguard as a separate case.
- Check who owns a value, how long it remains valid for each use and what supersedes it. Consider absent data, interruption, retries, historical records and [supported recovery](ssot.md#classify-removal-candidates) where relevant.

For example, an expired reservation might prevent checkout while the catalog still lists a product. Check both actions against their own contracts. Then try a product withdrawal. A single test of the checkout response would miss an unintended change to search.

## Return the requested result

For a decision or research review, name the choice or hypothesis, strongest observation and practical limit. Weigh the case for and against, recommend an option, explain consequences and identify what evidence could change the call.

For a **lead engineering prompt**, deliver one copy-ready assignment. Carry forward the corrected goal, useful findings and baseline, relevant paths and shared rules, settled trade-offs, scope, permissions and boundaries. Specify observable checks, including a [normal task](product-verification.md) when appropriate. Identify the delivery endpoint and remaining owner decisions. Omit superseded ideas, speculative restrictions and unnecessary checkpoints. Drafting ends with the prompt.
