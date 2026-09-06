import argparse, re, subprocess
from collections import defaultdict
from pathlib import Path

TITLES={"feat":"Features","fix":"Fixes","perf":"Performance","docs":"Documentation","refactor":"Refactoring","test":"Tests","build":"Build","ci":"CI","chore":"Maintenance"}
PATTERN=re.compile(r"^(?P<type>[a-z]+)(?:\((?P<scope>[^)]+)\))?(?P<breaking>!)?:\s+(?P<text>.+)$")
def parse(lines):
    groups=defaultdict(list); breaking=[]
    for line in lines:
        parts=line.strip().split("|",2); subject=parts[-1]; author=parts[1] if len(parts)==3 else None; m=PATTERN.match(subject)
        if not m: continue
        item={"text":m.group("text"),"scope":m.group("scope"),"author":author}
        groups[TITLES.get(m.group("type"),"Other")].append(item)
        if m.group("breaking"): breaking.append(item)
    return groups,breaking
def render(groups,breaking,version):
    out=[f"# {version}",""]
    if breaking: out += ["## ⚠ Breaking changes",*[f"- {x['text']}" for x in breaking],""]
    for title in TITLES.values():
        if title not in groups: continue
        out += [f"## {title}",*[f"- {('**'+x['scope']+':** ') if x['scope'] else ''}{x['text']}{(' — @'+x['author']) if x['author'] else ''}" for x in groups[title]],""]
    return "\n".join(out)
def git_lines(repo):
    result=subprocess.run(["git","-C",str(repo),"log","--pretty=format:%h|%an|%s"],capture_output=True,text=True,check=True)
    return result.stdout.splitlines()
def main(argv=None):
    p=argparse.ArgumentParser(description="Create release notes from Conventional Commits"); p.add_argument("source"); p.add_argument("--version",required=True); p.add_argument("--repo",action="store_true"); p.add_argument("--output","-o")
    a=p.parse_args(argv); lines=git_lines(a.source) if a.repo else Path(a.source).read_text().splitlines(); text=render(*parse(lines),a.version)
    Path(a.output).write_text(text) if a.output else print(text)
if __name__ == "__main__": main()
