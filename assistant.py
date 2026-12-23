"""GRC consultant assistant: one command line for day-to-day GRC work.

  py assistant.py list                                   list client workspaces
  py assistant.py new <slug> "Client name"               create a private client workspace
  py assistant.py next <slug> [--fr]                      the engagement in order: what is done, what to run next
  py assistant.py intake <slug> init [--fr]              scoping questionnaire (Excel) to send to the client
  py assistant.py intake <slug>                          what applies and why, regulators, scoping report
  py assistant.py evidence <slug> [YYYY-MM-DD] [--fr]    documents to request from the client (Excel to send back)
  py assistant.py proposal <slug> [--fr]                 phases, days, timeline and price range from the intake
  py assistant.py calendar <slug> [--fr]                 regulatory deadlines that apply (+ .ics for Outlook)
  py assistant.py incident <slug> "YYYY-MM-DD HH:MM" [--personal-data] [--major] [--exploited] [--fr]
                                                         who must be told, and by when, after an incident
  py assistant.py policy <slug> <type|list> [--fr] [--polish]   draft a policy from the client profile
  py assistant.py maturity <slug>                      ISO 27001 maturity report from assessment.csv
  py assistant.py supplier <slug> [supplier]             third-party assessment, risk register, PCI check
  py assistant.py gap <slug> init [--fr]                 ISO 27001 gap analysis: template + interview sheet
  py assistant.py gap <slug> [YYYY-MM-DD] [--fr]         score gap.csv: report, dated action plan, draft SoA
  py assistant.py ai <slug> init [--fr]                  AI Act + ISO 42001: inventory, gap template, interview sheet
  py assistant.py ai <slug> [YYYY-MM-DD] [--fr]          AI Act category and obligations per system, ISO 42001 gap
  py assistant.py agents <slug> init                     AI agents: register template + folder for exported files
  py assistant.py agents <slug> [YYYY-MM-DD] [--fr]      risks per AI agent, and questions to send to each owner
  py assistant.py ebios <slug> [YYYY-MM-DD] [--fr]       EBIOS RM risk analysis: the 5 workshops drafted, plus a workbook
  py assistant.py dashboard <slug> [YYYY-MM-DD] [--fr]   evidence register + one-page HTML dashboard for the client
  py assistant.py kb <slug>                              (re)build the client's knowledge base
  py assistant.py answer <slug> <questionnaire.csv>      draft answers to a customer questionnaire
  py assistant.py fill <slug> <questionnaire.xlsx>       fill the customer's own Excel file (copy in output/)
  py assistant.py ask <slug> "question"                  find the controls and evidence that answer a question

Every client lives in workspaces/<slug>/. Only the two fictional demos (velmora and brightlane) are
published; other workspaces are ignored by git and never leave this machine.
"""
import sys

from grc_assistant import workspace


def main(argv):
    if not argv or argv[0] in ("-h", "--help", "help"):
        print(__doc__)
        return
    cmd, args = argv[0], argv[1:]

    if cmd == "list":
        for slug in workspace.list_workspaces():
            ws = workspace.Workspace(slug)
            print(f"{slug:15} {ws.label}")
        return
    if cmd == "new":
        if len(args) < 2:
            raise SystemExit('Usage: assistant.py new <slug> "Client name"')
        print(f"Created private workspace: {workspace.create(args[0], args[1])}")
        return

    if not args:
        raise SystemExit(f"Usage: assistant.py {cmd} <workspace> ...  (see: assistant.py help)")
    ws = workspace.Workspace(args[0])

    if cmd == "maturity":
        from grc_assistant import maturity
        print(maturity.run(ws))
    elif cmd == "supplier":
        from grc_assistant import supplier
        print(supplier.run(ws, args[1] if len(args) > 1 else None))
    elif cmd == "kb":
        from grc_assistant import questionnaire
        print(questionnaire.build(ws))
    elif cmd == "answer":
        from grc_assistant import questionnaire
        if len(args) < 2:
            raise SystemExit("Usage: assistant.py answer <workspace> <questionnaire.csv>")
        print(questionnaire.answer(ws, args[1]))
    elif cmd == "gap":
        from grc_assistant import gap
        lang = "fr" if "--fr" in args else "en" if "--en" in args else None
        rest = [a for a in args[1:] if a not in ("--fr", "--en")]
        if rest and rest[0] == "init":
            print(gap.init(ws, lang))
        else:
            print(gap.analyse(ws, rest[0] if rest else None, lang))
    elif cmd == "dashboard":
        from grc_assistant import dashboard
        lang = "fr" if "--fr" in args else "en" if "--en" in args else None
        rest = [a for a in args[1:] if a not in ("--fr", "--en")]
        print(dashboard.build(ws, rest[0] if rest else None, lang))
    elif cmd == "ai":
        from grc_assistant import ai
        lang = "fr" if "--fr" in args else "en" if "--en" in args else None
        rest = [a for a in args[1:] if a not in ("--fr", "--en")]
        if rest and rest[0] == "init":
            print(ai.init(ws, lang))
        else:
            print(ai.analyse(ws, rest[0] if rest else None, lang))
    elif cmd == "intake":
        from grc_assistant import intake
        lang = "fr" if "--fr" in args else "en" if "--en" in args else None
        rest = [a for a in args[1:] if a not in ("--fr", "--en", "--force")]
        if rest and rest[0] == "init":
            print(intake.init(ws, lang, "--force" in args))
        else:
            print(intake.run(ws, lang))
    elif cmd in ("evidence", "proposal", "calendar", "policy", "isms", "domain", "ciso", "watch", "scan", "audit", "continuity", "ebios", "agents"):
        import importlib
        mod = importlib.import_module(f"grc_assistant.{ {'evidence': 'evidence', 'proposal': 'proposal', 'calendar': 'calendar_', 'policy': 'policy', 'isms': 'isms', 'domain': 'domaincheck', 'ciso': 'ciso_export', 'watch': 'watch', 'scan': 'vulnscan', 'audit': 'audit_ready', 'continuity': 'continuity', 'ebios': 'ebios', 'agents': 'agents'}[cmd] }")
        lang = "fr" if "--fr" in args else "en" if "--en" in args else None
        rest = [a for a in args[1:] if not a.startswith("--")]
        print(mod.run(ws, rest[0] if rest else None, lang, *([a for a in args if a.startswith("--") and a not in ("--fr", "--en")])))
    elif cmd == "incident":
        from grc_assistant import incident
        rest = [a for a in args[1:] if not a.startswith("--")]
        print(incident.run(ws, rest[0] if rest else None, "fr" if "--fr" in args else None,
                           personal="--personal-data" in args, major="--major" in args, exploited="--exploited" in args))
    elif cmd == "next":
        from grc_assistant import workflow
        print(workflow.show(ws, "fr" if "--fr" in args else "en"))
    elif cmd == "fill":
        from grc_assistant import excel
        if len(args) < 2:
            raise SystemExit("Usage: assistant.py fill <workspace> <questionnaire.xlsx>")
        print(excel.fill(ws, args[1]))
    elif cmd == "ask":
        from grc_assistant import questionnaire
        if len(args) < 2:
            raise SystemExit('Usage: assistant.py ask <workspace> "question"')
        print(questionnaire.ask(ws, " ".join(args[1:])))
    else:
        raise SystemExit(f"Unknown command '{cmd}'. See: assistant.py help")


if __name__ == "__main__":
    main(sys.argv[1:])
