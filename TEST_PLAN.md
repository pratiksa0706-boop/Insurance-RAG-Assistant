# Test Plan

Use an insurance PDF you are allowed to use. Confirm the expected answer and page from the source policy before recording.

| Test | Action | Expected result |
|---|---|---|
| Upload valid PDF | Upload text-based PDF | PDF processes and page count appears |
| No file | Click Process PDF without upload | Upload warning |
| Text extraction | Use selectable-text PDF | Text extracted page-wise |
| Relevant question | Ask about a clause in policy | Grounded answer and retrieved passages |
| Evidence | Expand retrieved text | Page number and excerpt visible |
| Unsupported question | Ask about something absent | Not-found response |
| Missing API key | Ask without key | Instruction to enter key |
| Scanned PDF | Upload image-only PDF | Clear no-readable-text message |

Demo: ask at least three policy-answerable questions and one question not answered by the policy. Do not assume every policy contains the example topics in README.
