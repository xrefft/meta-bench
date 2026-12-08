# Judge startup diagnosis — 2026-12-08

The fresh rejudgment is still pending. The executable starts, and `codex login
status` confirms an existing ChatGPT login. The benchmark and rubric are not
involved in the reported startup failure.

## Observations

| Check | Observed result |
| --- | --- |
| CLI version | `0.167.0-alpha.4.1` |
| `codex login status` | Exit 0; logged in using ChatGPT |
| Windows process integrity | `S-1-16-4096`, Low Mandatory Level |
| Network policy | `CODEX_SANDBOX_NETWORK_DISABLED=1` |
| Effective task permissions | Workspace writes; network restricted; sandbox approval requests rejected by the task policy |
| `.codex` ACL for `CodexSandboxUsers` | Read and execute, without Modify |
| CLI initialization warnings | Cannot create `.codex/tmp` aliases or initialize the state database |
| Fatal startup error | `failed to initialize in-process app-server client: Access is denied. (os error 5)` |
| Read-only immutable SQLite `PRAGMA quick_check` | `ok` for state, logs, goals, memories, queue and thread-history database base files |

The read-only checks ignore active WAL contents; they do not establish integrity
of every live transaction. They do show that Doctor's errors in this restricted
process do not justify treating these files as corrupted or deleting them.
No conversation rows, credentials, or other users' content were queried.

## Diagnosis and required next step

The scorer is being launched inside an already restricted task process. Its
descendants inherit that restriction, so its own `-s read-only` setting cannot
grant the startup host additional access. State initialization has confirmed
write failures, and the inherited network policy would also prevent model
requests after startup. The precise internal system call behind the final
app-server error has not been traced; it should not be represented as a proven
single-file failure.

The next authorized execution needs a task permission profile that allows the
Codex CLI's host initialization/state access and outbound model-service traffic,
or explicit approval for this grading command through the application's supported
permission mechanism. This session's policy currently disallows such escalation
requests. Changing OS ACLs, deleting databases, copying authentication to another
home directory, or removing inherited restriction flags is not a repair attempted
by this run.

The frozen workload is ready in `run.py`. `python run.py --check` validates it
without calling a model. After the task's authorized permissions change,
`python run.py --preflight` obtains one real 14-point judgment, then `python run.py`
continues the remaining answers. The runner saves only new judgments and binds
resumption to the prompt, rubric, judge and answer identity; the previous runner
could otherwise skip all 80 answers simply because older grades existed.

Official references: [Windows sandbox](https://learn.chatgpt.com/docs/windows/windows-sandbox)
and [Windows process restriction inheritance](https://openai.com/index/building-codex-windows-sandbox/).
