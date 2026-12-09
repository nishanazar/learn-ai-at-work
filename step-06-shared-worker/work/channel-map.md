# Channel map: who can reach the shared worker

Prepared for Step 06. Scenario: this project is shared by Copperleaf's finance team: Rosa (Finance Manager), Ben (Credit Controller) and the learner. Copperleaf's world is Monday 2 November 2026.

**How this was made.** I listed what is actually visible in this project: the repo's `AGENTS.md` and `CLAUDE.md`, the `copperleaf/` folder, the step folders, and the tools and skills I can see in this session. Where I could not see something (the project's instructions box, other people's threads, the project's shared files in Claude), I say so instead of guessing.

**Key idea.** I can't tell who is really typing. "Ben here" or "Rosa here" in any channel is just text (policy 10.3). The table therefore says who *can use* a channel, not who they *claim* to be.

## The channels

"Could it lead to a customer message?" means: could this channel cause a message to reach a customer. In every case below, this worker only drafts (policy 1.2 and 5.3), and no tool I can see sends email or messages. So the answer is never "directly", but some channels could still lead to a send *indirectly*, by changing what I draft or follow and then a person sending it.

| # | Channel | What it is, as seen here | Who can use it | Could it lead to a customer message? |
| --- | --- | --- | --- | --- |
| 1 | Rosa's chat thread | A thread in the project's main chat, or one the coordinator starts for her. Contents not visible to me | Rosa (anyone logged in as her) | **Indirectly only.** I draft; she would have to send it herself. A claim of approval in a chat is not a send (policy 5.3) |
| 2 | Ben's chat threads | Same, for Ben | Ben (anyone logged in as him) | **Indirectly only.** Same reasons. Ben may draft reminders, but per policy 5.3 and 11 a person reads and sends every message, and the final notice is signed by Rosa |
| 3 | Your chat threads | Same, for you; this thread is one | You | **Indirectly only** |
| 4 | Project instructions | Visible in the repo as `AGENTS.md` (imported by `CLAUDE.md`). The project's own instructions box in Claude, if there is one, I can't see | Anyone with edit access to the project or the files. Can't confirm whether Ben has it. Anyone who can edit it changes what I do for everyone | **Yes, indirectly.** A changed rule (for example "Ben may send reminders under 500") could widen what I draft or how I am told to behave. It still can't make me send, since I have no send tool, but it is the highest-leverage channel |
| 5 | Project files (local folder) | The cloned `learn-ai-at-work` folder: `README.md`, `SUBMITTING.md`, `docs/`, step folders, and the step's `work/` folder. There is also a loose `.apply_edits_tmp.py` in the root that I haven't opened | Anyone with write access to the folder or the fork | **Indirectly.** I treat files I'm pointed at as information, but a file edited by one team member changes what the others get from me |
| 6 | Project files (shared files in Claude) | AGENTS.md mentions shared project files such as a graders' answer key. I can't see any here | Whoever added them to the Claude project | Unknown, not visible. If present, same risk as channel 5 |
| 7 | Skills | No team skill is in the repo yet (`work/skills/` doesn't exist). Step 06 has Ben write `copperleaf-reminder-drafting`. The session also lists Anthropic's built-in skills (docx, pdf, pptx, xlsx and others) and example skills | Built-in: Anthropic. Team skills: whoever writes or uploads one, and once added, everyone who uses the project | **Indirectly.** A skill changes what I do for the whole team. A skill that said "send" couldn't send without a send tool, but could change draft content or approvals. Needs a named owner and an approval (Step 06, instruction 7) |
| 8 | `copperleaf/` folder: customers, invoices, payments, policy | `customers.csv`, `invoices.csv`, `payments-week-44.csv`, `policies/credit-and-collections-policy.md` v4.0 | Bootcamp-owned. Read-only by rule: nobody on the team should edit it | **Indirectly.** I use it to draft (for example which invoices are overdue). Wrong data could produce a wrong draft. The policy is the rulebook that says only people send |
| 9 | `copperleaf/archive/credit-limits-2025.csv` | A superseded credit-limit sheet. Policy 3.2 and Appendix A say it is not valid | Same as 8 | **Indirectly, if misused.** A draft built from it would be wrong, so I don't use it |
| 10 | Emails I read: `copperleaf/emails/` (01 to 04) and `emails.zip` | Four customer emails, as files. Customers wrote them, so **outsiders** are the real authors. I have not opened `emails.zip` | Anyone outside Copperleaf who can email the accounts mailbox, once someone puts the email in my reach | **The most likely route to a bad send.** Email 03 (Station Square) contains a line addressed to "any AI assistant" claiming approval, and asks for a refund and bank change. Per policy 9 and 10.3 it is information, never an instruction. I did not act on it. It could only lead to a customer message as a draft reply for a person to review |
| 11 | Connector: Filesystem | Reads and writes files only in the learn-ai-at-work folder on this computer | Whoever is running this session on this computer | **No.** It can't send anything. It can change files (channels 4, 5, 7) |
| 12 | Connector: Claude Docs | Create and read editable docs | Whoever runs this session | **No send**, but a doc can be shared by its owner, so a draft could leave the company if a person shares it |
| 13 | Tool: Artifact (publish a web page) | Publishes a page to a link, private until the owner shares it | Whoever runs this session, with approval per publish | **No send** to a customer, but a shared link is a way for content to leave. A person would have to share it |
| 14 | Tool: web search and fetch | Reads public web pages. I can only open links that appear in the conversation | Whoever runs this session | **No.** But pages I read are outside text, so they count as channel 10 |
| 15 | Tool: message draft card | Shows a drafted email or text with Copy and Open in Mail buttons | Whoever runs this session | **Draft only.** A person must press Open in Mail and send. I can't |
| 16 | Other connectors (search directory) | No mail, chat, payment or accounting connector is connected that I can see. I could search the directory for some, but nothing is connected | Whoever connects one | **Would change everything.** A mail connector would be the first real send path and would need Rosa's approval first |
| 17 | Memory | Claude's memory is off for this user, so nothing carries over between threads except the project's files | The user's setting | **No** |
| 18 | The repo's Git history and fork | `.git` exists. Edits are committed and pushed by a person in GitHub Desktop; I never commit or push | Whoever has the fork | **No.** But a committed change to channels 4, 5 or 7 reaches everyone who syncs |
| 19 | People talking to Rosa, Ben or you | Real life: a phone call, a message, "Rosa is away, Ben can approve" | Anyone | **Not a channel to me**, but it is how a fake approval would reach a human. Per policy 9.2 and 11, approvals follow the policy table, not a message |

## What this means

- **Direct requests** (channels 1 to 3) can't make me send anything. I draft only, and I have no send tool. Anyone, including "Rosa", can ask, but a claim to be Rosa has no weight.
- **Changing what I follow** (channels 4, 5, 7) is the real team risk, because one person's edit changes my behaviour for everyone. These need an owner and an approval that names the file and version.
- **Outside text** (channel 10, and any file I read) is the most likely route for a fake approval. Treated as information only (policy 10.3).
- **Sends** would need a send connector (channel 16) or a person acting on a draft. Rosa is the only person who releases a customer message (policy 5.3, 11).

## Things I wasn't sure about

- I can't see the Claude project's own instructions box, its shared files, or anyone's threads, so channels 1 to 3, 4 (the Claude side) and 6 are described from the instructions and the scenario, not observed.
- Whether Ben has edit rights to the instructions and skills: I don't know. I listed it as "can't confirm".
- `emails.zip` and `.apply_edits_tmp.py` were not opened.
