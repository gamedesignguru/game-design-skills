import { useMemo, useState } from 'react';
import {
  Check,
  ChevronDown,
  Copy,
  Cpu,
  ExternalLink,
  Layers,
  Search,
  ShieldCheck,
  Sparkles,
  Terminal,
  X,
} from 'lucide-react';
import catalogData from './data/catalog.json';

interface SkillEntry {
  name: string;
  brother: string;
  layer: string;
  description: string;
  triggers: string[];
  negative_triggers: string[];
  upstream_heritage: string[];
  mcp_tools: string[];
  artifacts: string[];
  path: string;
}

interface BrotherEntry {
  id: string;
  name: string;
  title: string;
  accent: string;
  tagline: string;
  summary: string;
  samplePrompt: string;
  handsOff: string;
  portrait: string;
  skillCount: number;
  skills: string[];
}

interface EngineEntry {
  id: string;
  name: string;
  description: string;
  path: string;
}

const QUICK_START_TABS = [
  {
    id: 'install',
    label: 'Workspace Install',
    code: `git clone https://github.com/gamedesignguru/game-design-skills.git\ncd game-design-skills\npython3 scripts/sync_adapters.py`,
  },
  {
    id: 'agent',
    label: 'Paste to Agent',
    code: `Load studio-router and inspect this project. Set engine: unity and modes.rigor: minimal in project.yaml, then walk me through my next step.`,
  },
  {
    id: 'mcp',
    label: 'Remote MCP',
    code: `{\n  "mcpServers": {\n    "four-brothers": {\n      "url": "https://api.skills.gamedesignguru.com/mcp"\n    }\n  }\n}`,
  },
];

const MCP_CLIENT_TABS = [
  {
    id: 'antigravity',
    label: 'Antigravity (Local Stdio)',
    code: `{\n  "mcpServers": {\n    "four-brothers": {\n      "command": "python",\n      "args": ["C:/_projects/game-design-skills/mcp-server/stdio_server.py"],\n      "enabled": true\n    }\n  }\n}`,
  },
  {
    id: 'claude',
    label: 'Claude Code',
    code: `claude mcp add four-brothers -- python3 ./mcp-server/stdio_server.py\n# Or connect remotely:\nclaude mcp add --transport http four-brothers https://api.skills.gamedesignguru.com/mcp`,
  },
  {
    id: 'codex',
    label: 'OpenAI Codex',
    code: `[mcp_servers.four-brothers]\ncommand = "python3"\nargs = ["./mcp-server/stdio_server.py"]`,
  },
  {
    id: 'curl',
    label: 'Public REST API',
    code: `curl -X POST https://api.skills.gamedesignguru.com/api/v1/tools/pilot_scope_check \\\n  -H "Content-Type: application/json" \\\n  -d '{"total_planned_baseline":10,"implemented_baseline":8,"discovered_additions":1,"cut_items":0}'`,
  },
];

const LIFECYCLE_PHASES = [
  {
    phase: 'Phase 1 · Spark to Brief',
    brothers: 'Pitch',
    accent: '#F59E0B',
    price: 'Free Paper Prototype',
    summary:
      'Start in minimal rigor. Use spark-lens and one-page-gdd to lock design/game-brief.md, then test the core loop via prototype-strategy on paper or Excalidraw before opening Unity.',
  },
  {
    phase: 'Phase 2 · Market Check & Slice Plan',
    brothers: 'Profit + Pilot',
    accent: '#06B6D4',
    price: 'W.A.R. DNA & Tickets',
    summary:
      'Profit runs steam-tag-optimizer and market-roadmap against 21k+ Steam titles while Pilot uses grill-and-spec and to-tickets to slice Gold -> Prototype into vertical tracer bullets.',
  },
  {
    phase: 'Phase 3 · Unity 6 Build & Feel Loops',
    brothers: 'Proto + Pilot',
    accent: '#A855F7',
    price: '~$3 Paid itch.io Slice',
    summary:
      'Proto builds pure C# Core + ScriptableObject Unity 6 slices, dials in hit-stop & trauma via game-feel-and-playability, and Pilot enforces scope-check math against git log.',
  },
  {
    phase: 'Phase 4 · Storefront Polish & Ship',
    brothers: 'Profit + Proto',
    accent: '#10B981',
    price: 'Demo -> $14.99 Steam',
    summary:
      'Profit audits the Steam Coming Soon page, 45s gameplay-first trailer, and Next Fest funnel emails while Proto executes 8-dim QA and SteamPipe / itch.io butler releases.',
  },
];

const FAQ_ITEMS = [
  {
    q: 'Do I have to use all 32 skills or follow a strict process?',
    a: 'No. Start with modes.rigor: minimal and talk to studio-router in plain language. You can use Proto solely for Unity C# architecture and game-feel passes, or bring in Pitch, Pilot, and Profit only when you hit design, scoping, or Steam-page questions.',
  },
  {
    q: "Won't 32 skills bloat my agent's context window?",
    a: 'No. Only skill frontmatter (name and description) is indexed up front, and non-Unity engines stay completely unindexed inside engines/. Full SKILL.md instructions load only when studio-router or your prompt activates a specific skill, and multi-agent pipelines collapse automatically under team.size: individual.',
  },
  {
    q: 'How does this work across Antigravity, Claude Code, and Codex without duplicating files?',
    a: 'All canonical skill bodies live once inside .skills/. Running python3 scripts/sync_adapters.py generates thin discovery adapters in .agents/skills/ (Antigravity & Codex) and .claude/skills/ (Claude Code), while CLAUDE.md imports @AGENTS.md.',
  },
  {
    q: 'Should I open my Unity project folder directly in my AI agent?',
    a: 'On Windows especially, keep your live Unity project at a short root path (e.g. C:\\_projects\\MyGame) to protect Unity Bee/PackageCache builds from 260-char MAX_PATH failures, and open a workspace that shares design/, production/, marketing/, and your Unity code cleanly.',
  },
  {
    q: 'Will Profit or Proto publish to Steam or modify my scenes without asking?',
    a: 'No. Profit drafts audits, tags, and outreach locally and requires explicit confirmation before any external publishing action. Proto enforces dryRun rehearsal, NeverInSemi high-risk gates, and Domain Reload rollback checks before destructive Editor operations.',
  },
];

function CopyButton({ text, label = 'Copy' }: { text: string; label?: string }) {
  const [copied, setCopied] = useState(false);
  const handleCopy = () => {
    navigator.clipboard.writeText(text);
    setCopied(true);
    setTimeout(() => setCopied(false), 1600);
  };
  return (
    <button
      type="button"
      onClick={handleCopy}
      className="inline-flex items-center gap-1.5 rounded border border-[#27272A] bg-[#18181B] px-2.5 py-1 font-mono text-[11px] text-[#A1A1AA] transition hover:border-[#3F3F46] hover:text-[#FAFAFA]"
    >
      {copied ? <Check className="h-3.5 w-3.5 text-[#10B981]" /> : <Copy className="h-3.5 w-3.5" />}
      {copied ? 'Copied' : label}
    </button>
  );
}

function localRouteFallback(prompt: string) {
  const lower = prompt.toLowerCase();
  const skills = catalogData.skills as SkillEntry[];
  let brother = 'pitch';
  if (lower.includes('@pilot') || /(scope|ticket|cut|fellowship|milestone|retro)/.test(lower)) brother = 'pilot';
  else if (lower.includes('@profit') || /(steam|tag|price|trailer|funnel|email|next fest)/.test(lower)) brother = 'profit';
  else if (lower.includes('@proto') || /(unity|c#|feel|hit-stop|qa|build|slice|shader|tilemap)/.test(lower)) brother = 'proto';
  const match = skills.find((s) => s.brother === brother);
  return {
    dispatched_to: brother,
    recommended_skill: match?.name ?? brother,
    skill_path: match?.path ?? `.skills/${brother}/SKILL.md`,
  };
}

export default function App() {
  const brothers = catalogData.brothers as BrotherEntry[];
  const skills = catalogData.skills as SkillEntry[];
  const engines = catalogData.engines as EngineEntry[];

  const [quickTab, setQuickTab] = useState(QUICK_START_TABS[0].id);
  const [mcpTab, setMcpTab] = useState(MCP_CLIENT_TABS[0].id);
  const [activeBrotherFilter, setActiveBrotherFilter] = useState<string>('all');
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedSkill, setSelectedSkill] = useState<SkillEntry | null>(null);
  const [showEngines, setShowEngines] = useState(false);
  const [openFaq, setOpenFaq] = useState<number | null>(0);
  const [routerPrompt, setRouterPrompt] = useState('@proto Build a parry vertical slice in Unity 6 and audit GC allocations');

  const baseUrl = import.meta.env.BASE_URL || '/';

  const filteredSkills = useMemo(() => {
    const q = searchQuery.trim().toLowerCase();
    return skills.filter((s) => {
      if (activeBrotherFilter !== 'all' && s.brother !== activeBrotherFilter) return false;
      if (!q) return true;
      return (
        s.name.toLowerCase().includes(q) ||
        s.description.toLowerCase().includes(q) ||
        s.layer.toLowerCase().includes(q) ||
        s.triggers.some((t) => t.toLowerCase().includes(q)) ||
        s.upstream_heritage.some((u) => u.toLowerCase().includes(q))
      );
    });
  }, [skills, activeBrotherFilter, searchQuery]);

  const brotherAccentMap = useMemo(() => {
    const map: Record<string, string> = {};
    for (const b of brothers) map[b.id] = b.accent;
    return map;
  }, [brothers]);

  const simulatedRoute = useMemo(() => localRouteFallback(routerPrompt), [routerPrompt]);

  const activeQuickSnippet = QUICK_START_TABS.find((t) => t.id === quickTab) ?? QUICK_START_TABS[0];
  const activeMcpSnippet = MCP_CLIENT_TABS.find((t) => t.id === mcpTab) ?? MCP_CLIENT_TABS[0];

  return (
    <div className="min-h-screen bg-[#09090B] text-[#FAFAFA]">
      {/* 1. Sticky Top Nav */}
      <header className="sticky top-0 z-40 border-b border-[#27272A] bg-[#09090B]/90 backdrop-blur-md">
        <div className="mx-auto flex h-16 max-w-6xl items-center justify-between px-4 sm:px-6">
          <a href="#" className="flex items-center gap-2.5">
            <span className="flex h-8 w-8 items-center justify-center rounded border border-[#27272A] bg-[#131315] font-mono text-xs font-semibold text-[#F59E0B]">
              4B
            </span>
            <span className="font-mono text-xs font-medium tracking-tight text-[#FAFAFA] sm:text-sm">
              gamedesignguru/game-design-skills
            </span>
            <span className="hidden rounded border border-[#27272A] bg-[#131315] px-1.5 py-0.5 font-mono text-[10px] text-[#A1A1AA] sm:inline-block">
              v1.0
            </span>
          </a>

          <nav className="hidden items-center gap-6 text-xs text-[#A1A1AA] md:flex">
            <a href="#brothers" className="transition hover:text-[#FAFAFA]">
              The Brothers
            </a>
            <a href="#catalog" className="transition hover:text-[#FAFAFA]">
              Catalog ({catalogData.totalSkills})
            </a>
            <a href="#workflow" className="transition hover:text-[#FAFAFA]">
              Workflow
            </a>
            <a href="#mcp-api" className="transition hover:text-[#FAFAFA]">
              Public API / MCP
            </a>
            <a href="#faq" className="transition hover:text-[#FAFAFA]">
              FAQ
            </a>
          </nav>

          <div className="flex items-center gap-2.5">
            <span className="hidden items-center gap-1.5 rounded border border-[#27272A] bg-[#131315] px-2.5 py-1 font-mono text-[11px] text-[#10B981] lg:inline-flex">
              <span className="h-1.5 w-1.5 rounded-full bg-[#10B981]" />
              API + MCP Ready
            </span>
            <a
              href="https://github.com/gamedesignguru/game-design-skills"
              target="_blank"
              rel="noreferrer"
              className="inline-flex items-center gap-1.5 rounded bg-[#FAFAFA] px-3 py-1.5 text-xs font-semibold text-[#09090B] transition hover:bg-[#E4E4E7]"
            >
              GitHub
              <ExternalLink className="h-3.5 w-3.5" />
            </a>
          </div>
        </div>
      </header>

      {/* 2. Hero & Quick Start Terminal */}
      <section className="dot-grid border-b border-[#27272A] py-16 sm:py-20">
        <div className="mx-auto max-w-5xl px-4 text-center sm:px-6">
          <div className="label-caps inline-flex items-center gap-2 rounded border border-[#27272A] bg-[#131315] px-3 py-1.5 text-[#06B6D4]">
            <span className="h-1.5 w-1.5 rounded-full bg-[#06B6D4]" />
            Unity 6 First-Class · Antigravity · Claude Code · Codex
          </div>

          <h1 className="mx-auto mt-6 max-w-3xl text-4xl font-bold tracking-tight text-[#FAFAFA] sm:text-5xl lg:text-6xl">
            Four Brothers. One Solo Unity Studio.
          </h1>

          <p className="mx-auto mt-5 max-w-2xl text-base leading-relaxed text-[#A1A1AA] sm:text-lg">
            Stop wrestling 50-agent org charts or scattered prompts.{' '}
            <code className="font-mono text-sm text-[#FAFAFA]">game-design-skills</code> gives your AI coding agent one
            master <code className="font-mono text-sm text-[#06B6D4]">studio-router</code> and four focused
            partners—<strong className="text-[#F59E0B]">Pitch</strong>,{' '}
            <strong className="text-[#06B6D4]">Pilot</strong>, <strong className="text-[#10B981]">Profit</strong>, and{' '}
            <strong className="text-[#A855F7]">Proto</strong>—to ship your Unity 6 game from spark to Steam.
          </p>

          <div className="mt-8 flex flex-wrap items-center justify-center gap-3">
            <a
              href="#brothers"
              className="rounded bg-[#FAFAFA] px-5 py-2.5 text-sm font-semibold text-[#09090B] transition hover:bg-[#E4E4E7]"
            >
              Explore the Four Brothers
            </a>
            <a
              href="#quick-start"
              className="rounded border border-[#27272A] bg-[#131315] px-5 py-2.5 text-sm font-medium text-[#FAFAFA] transition hover:border-[#3F3F46]"
            >
              30-Second Quick Start
            </a>
          </div>

          <div className="mt-8 flex flex-wrap items-center justify-center gap-x-6 gap-y-2 text-xs text-[#A1A1AA]">
            <span>Unity 6 First-Class</span>
            <span>·</span>
            <span>Cross-IDE Native (.skills/)</span>
            <span>·</span>
            <span>{catalogData.totalSkills} Curated Skills</span>
            <span>·</span>
            <span>Deterministic Scope &amp; Safety Gates</span>
            <span>·</span>
            <span>Public REST + MCP Gateway</span>
          </div>

          {/* Tabbed Quick Start Card */}
          <div
            id="quick-start"
            className="mx-auto mt-10 max-w-3xl overflow-hidden rounded-md border border-[#27272A] bg-[#030303] text-left shadow-2xl"
          >
            <div className="flex flex-wrap items-center justify-between gap-2 border-b border-[#27272A] bg-[#131315] px-3 py-2">
              <div className="flex flex-wrap gap-1.5">
                {QUICK_START_TABS.map((tab) => (
                  <button
                    key={tab.id}
                    type="button"
                    onClick={() => setQuickTab(tab.id)}
                    className={`rounded px-2.5 py-1 font-mono text-xs transition ${
                      quickTab === tab.id
                        ? 'bg-[#27272A] text-[#FAFAFA]'
                        : 'text-[#A1A1AA] hover:text-[#FAFAFA]'
                    }`}
                  >
                    {tab.label}
                  </button>
                ))}
              </div>
              <CopyButton text={activeQuickSnippet.code} />
            </div>
            <pre className="overflow-x-auto p-4 font-mono text-xs leading-relaxed text-[#E4E4E7] sm:text-sm">
              <code>{activeQuickSnippet.code}</code>
            </pre>
          </div>
        </div>
      </section>

      {/* 3. The Four Brothers Grid + 3-Step Router Strip */}
      <section id="brothers" className="border-b border-[#27272A] py-16 sm:py-20">
        <div className="mx-auto max-w-6xl px-4 sm:px-6">
          <div className="max-w-2xl">
            <span className="label-caps text-[#F59E0B]">01 · The Studio Partners</span>
            <h2 className="mt-2 text-3xl font-bold tracking-tight">Meet the Brothers</h2>
            <p className="mt-3 text-sm leading-relaxed text-[#A1A1AA] sm:text-base">
              You never have to memorize 32 commands. Talk naturally and{' '}
              <code className="font-mono text-xs text-[#FAFAFA]">studio-router</code> detects your lifecycle stage (
              <code className="font-mono text-xs">BLANK</code> through <code className="font-mono text-xs">SHIPPING</code>)
              or routes directly when you call <code className="font-mono text-xs">@pitch</code>,{' '}
              <code className="font-mono text-xs">@pilot</code>, <code className="font-mono text-xs">@profit</code>, or{' '}
              <code className="font-mono text-xs">@proto</code>.
            </p>
          </div>

          <div className="mt-10 grid gap-6 md:grid-cols-2">
            {brothers.map((b) => (
              <article
                key={b.id}
                className="group relative flex flex-col overflow-hidden rounded-md border border-[#27272A] bg-[#131315] transition hover:border-[#3F3F46]"
                style={{ borderTopWidth: '2px', borderTopColor: b.accent }}
              >
                <div className="flex flex-col gap-5 p-6 sm:flex-row sm:items-start">
                  <div
                    className="relative h-44 w-36 shrink-0 overflow-hidden rounded border border-[#27272A] bg-[#09090B]"
                    style={{
                      boxShadow: `0 0 28px ${b.accent}22`,
                    }}
                  >
                    <img
                      src={`${baseUrl}${b.portrait}`}
                      alt={`${b.name} portrait`}
                      className="h-full w-full object-cover object-top"
                      loading="lazy"
                    />
                    <div
                      className="pointer-events-none absolute inset-x-0 bottom-0 h-10"
                      style={{
                        background: 'linear-gradient(to top, rgba(19,19,21,0.9), transparent)',
                      }}
                    />
                  </div>

                  <div className="flex-1">
                    <div className="flex flex-wrap items-center justify-between gap-2">
                      <div>
                        <h3 className="text-xl font-bold" style={{ color: b.accent }}>
                          {b.name}
                        </h3>
                        <p className="text-xs text-[#A1A1AA]">{b.title}</p>
                      </div>
                      <span
                        className="rounded border px-2 py-0.5 font-mono text-[11px]"
                        style={{
                          borderColor: `${b.accent}55`,
                          color: b.accent,
                          backgroundColor: `${b.accent}12`,
                        }}
                      >
                        {b.skillCount} SKILLS
                      </span>
                    </div>

                    <p className="mt-3 text-sm italic text-[#E4E4E7]">“{b.tagline}”</p>
                    <p className="mt-2.5 text-xs leading-relaxed text-[#A1A1AA] sm:text-sm">{b.summary}</p>
                  </div>
                </div>

                <div className="mt-auto space-y-3 border-t border-[#27272A] bg-[#0C0C0E] px-6 py-4">
                  <div className="flex flex-wrap gap-1.5">
                    {b.skills.map((skillName) => (
                      <button
                        key={skillName}
                        type="button"
                        onClick={() => {
                          const found = skills.find((s) => s.name === skillName);
                          if (found) setSelectedSkill(found);
                        }}
                        className="rounded border border-[#27272A] bg-[#131315] px-2 py-0.5 font-mono text-[11px] text-[#D4D4D8] transition hover:border-[#52525B] hover:text-white"
                      >
                        {skillName}
                      </button>
                    ))}
                  </div>

                  <div className="rounded border border-[#27272A] bg-[#030303] p-3">
                    <div className="mb-1.5 flex items-center justify-between">
                      <span className="label-caps text-[#A1A1AA]">Try Saying</span>
                      <CopyButton text={b.samplePrompt} label="Copy Prompt" />
                    </div>
                    <p className="font-mono text-xs leading-relaxed text-[#D4D4D8]">{b.samplePrompt}</p>
                  </div>

                  <p className="text-[11px] text-[#71717A]">
                    <strong className="text-[#A1A1AA]">Hands Off:</strong> {b.handsOff}
                  </p>
                </div>
              </article>
            ))}
          </div>

          {/* 3-Step Router Flow */}
          <div className="mt-10 grid gap-4 md:grid-cols-3">
            {[
              {
                num: '01',
                title: 'Inspect State',
                body: 'studio-router reads project.yaml and scans your workspace to detect BLANK through SHIPPING and active engine (unity by default).',
              },
              {
                num: '02',
                title: 'Route or Override',
                body: 'Calls to @pitch, @pilot, @profit, or @proto load immediately; natural prompts classify via strict negative-routing boundaries.',
              },
              {
                num: '03',
                title: "Load Only What's Needed",
                body: 'Only the selected brother SKILL.md and needed references enter context—keeping solo sessions crisp and token-efficient.',
              },
            ].map((step) => (
              <div key={step.num} className="rounded-md border border-[#27272A] bg-[#131315] p-5">
                <span className="font-mono text-xs text-[#06B6D4]">STEP {step.num}</span>
                <h4 className="mt-1.5 text-sm font-semibold">{step.title}</h4>
                <p className="mt-1.5 text-xs leading-relaxed text-[#A1A1AA]">{step.body}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* 4. Interactive 32-Skill Catalog */}
      <section id="catalog" className="border-b border-[#27272A] py-16 sm:py-20">
        <div className="mx-auto max-w-6xl px-4 sm:px-6">
          <div className="flex flex-col justify-between gap-4 md:flex-row md:items-end">
            <div>
              <span className="label-caps text-[#A855F7]">02 · Single-Manifest Catalog</span>
              <h2 className="mt-2 text-3xl font-bold tracking-tight">
                Explore the {catalogData.totalSkills}-Skill Catalog
              </h2>
              <p className="mt-2 max-w-2xl text-sm text-[#A1A1AA]">
                Generated directly from <code className="font-mono text-xs text-[#FAFAFA]">.skills/</code> so the
                landing page and API never drift from actual <code className="font-mono text-xs">SKILL.md</code>{' '}
                playbooks.
              </p>
            </div>
            <button
              type="button"
              onClick={() => setShowEngines((v) => !v)}
              className="inline-flex items-center gap-2 self-start rounded border border-[#27272A] bg-[#131315] px-3.5 py-2 font-mono text-xs text-[#FAFAFA] transition hover:border-[#3F3F46]"
            >
              <Cpu className="h-3.5 w-3.5 text-[#06B6D4]" />
              Lazy Engines ({engines.length})
              <ChevronDown className={`h-3.5 w-3.5 transition ${showEngines ? 'rotate-180' : ''}`} />
            </button>
          </div>

          {showEngines && (
            <div className="mt-5 grid gap-3 rounded-md border border-[#27272A] bg-[#131315] p-4 sm:grid-cols-2 lg:grid-cols-3">
              {engines.map((eng) => (
                <div key={eng.id} className="rounded border border-[#27272A] bg-[#09090B] p-3">
                  <div className="flex items-center justify-between">
                    <span className="font-mono text-xs font-semibold text-[#06B6D4]">{eng.id}</span>
                    <span className="rounded bg-[#18181B] px-1.5 py-0.5 font-mono text-[10px] text-[#A1A1AA]">
                      unindexed
                    </span>
                  </div>
                  <p className="mt-1.5 text-xs text-[#A1A1AA]">{eng.description}</p>
                </div>
              ))}
            </div>
          )}

          {/* Filter Pills + Search */}
          <div className="mt-8 flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
            <div className="flex flex-wrap gap-2">
              <button
                type="button"
                onClick={() => setActiveBrotherFilter('all')}
                className={`rounded border px-3 py-1.5 font-mono text-xs transition ${
                  activeBrotherFilter === 'all'
                    ? 'border-[#FAFAFA] bg-[#FAFAFA] text-[#09090B]'
                    : 'border-[#27272A] bg-[#131315] text-[#A1A1AA] hover:text-[#FAFAFA]'
                }`}
              >
                All ({skills.length})
              </button>
              {brothers.map((b) => (
                <button
                  key={b.id}
                  type="button"
                  onClick={() => setActiveBrotherFilter(b.id)}
                  className="rounded border px-3 py-1.5 font-mono text-xs transition"
                  style={
                    activeBrotherFilter === b.id
                      ? { borderColor: b.accent, backgroundColor: `${b.accent}22`, color: b.accent }
                      : { borderColor: '#27272A', backgroundColor: '#131315', color: '#A1A1AA' }
                  }
                >
                  {b.name} ({b.skillCount})
                </button>
              ))}
            </div>

            <div className="relative w-full sm:w-80">
              <Search className="pointer-events-none absolute top-2.5 left-3 h-4 w-4 text-[#71717A]" />
              <input
                type="search"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                placeholder="Search skills, triggers, Unity..."
                className="w-full rounded border border-[#27272A] bg-[#0C0C0E] py-2 pr-3 pl-9 text-xs text-[#FAFAFA] placeholder:text-[#71717A] focus:border-[#52525B] focus:outline-none"
              />
            </div>
          </div>

          <div className="mt-6 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
            {filteredSkills.map((skill) => {
              const accent = brotherAccentMap[skill.brother] || '#FAFAFA';
              return (
                <button
                  key={skill.name}
                  type="button"
                  onClick={() => setSelectedSkill(skill)}
                  className="flex flex-col rounded-md border border-[#27272A] bg-[#131315] p-4 text-left transition hover:border-[#52525B] hover:bg-[#18181B]"
                >
                  <div className="flex w-full items-center justify-between gap-2">
                    <span
                      className="rounded px-2 py-0.5 font-mono text-[10px] font-semibold uppercase"
                      style={{ backgroundColor: `${accent}18`, color: accent }}
                    >
                      {skill.brother} · {skill.layer}
                    </span>
                    {skill.mcp_tools.length > 0 && (
                      <span className="font-mono text-[10px] text-[#06B6D4]">MCP</span>
                    )}
                  </div>
                  <h3 className="mt-3 font-mono text-sm font-semibold text-[#FAFAFA]">{skill.name}</h3>
                  <p className="mt-1.5 line-clamp-3 text-xs leading-relaxed text-[#A1A1AA]">{skill.description}</p>
                  <div className="mt-auto pt-3 font-mono text-[10px] text-[#71717A]">
                    Heritage: {skill.upstream_heritage.slice(0, 2).join(', ')}
                  </div>
                </button>
              );
            })}
          </div>
        </div>
      </section>

      {/* 5. Unity-First & Lazy-Engine Split Callout */}
      <section className="border-b border-[#27272A] py-16">
        <div className="mx-auto grid max-w-6xl gap-6 px-4 sm:px-6 md:grid-cols-2">
          <div className="rounded-md border border-[#27272A] bg-[#131315] p-6">
            <span className="label-caps text-[#A855F7]">Unity 6 Default</span>
            <h3 className="mt-2 text-xl font-bold">Built for Unity 6 Out of the Box</h3>
            <p className="mt-2.5 text-sm leading-relaxed text-[#A1A1AA]">
              <strong>Proto</strong> defaults to Unity 6 (<code className="font-mono text-xs">6000.x</code>) with pure
              C# <code className="font-mono text-xs">Core</code> assemblies, ScriptableObject bridges, UI Toolkit MVVM,
              Excalidraw/Tiled/LDtk pipelines, Windows <code className="font-mono text-xs">MAX_PATH</code> safeguards,
              and live Editor control through <code className="font-mono text-xs">unity</code> CLI (
              <code className="font-mono text-xs">com.unity.pipeline</code>) and MCP.
            </p>
          </div>
          <div className="rounded-md border border-[#27272A] bg-[#131315] p-6">
            <span className="label-caps text-[#06B6D4]">Zero-Bloat Engine Packs</span>
            <h3 className="mt-2 text-xl font-bold">Using Godot, Unreal, Bevy, or Phaser?</h3>
            <p className="mt-2.5 text-sm leading-relaxed text-[#A1A1AA]">
              Non-Unity engine packs sit unindexed inside <code className="font-mono text-xs">engines/</code> so they
              consume zero tokens during Unity work. Need Godot or Unreal for a jam? Run{' '}
              <code className="font-mono text-xs text-[#FAFAFA]">python3 scripts/sync_adapters.py --engine godot</code>{' '}
              and <strong>Pitch</strong>, <strong>Pilot</strong>, and <strong>Profit</strong> stay seamlessly intact.
            </p>
          </div>
        </div>
      </section>

      {/* 6. 4-Phase Solo Lifecycle + Hold Em Towers Showcase */}
      <section id="workflow" className="border-b border-[#27272A] py-16 sm:py-20">
        <div className="mx-auto max-w-6xl px-4 sm:px-6">
          <span className="label-caps text-[#10B981]">03 · Paid Prototype Pipeline</span>
          <h2 className="mt-2 text-3xl font-bold tracking-tight">From Raw Spark to Shipped Steam Build</h2>

          <div className="mt-8 grid gap-4 md:grid-cols-2 lg:grid-cols-4">
            {LIFECYCLE_PHASES.map((item) => (
              <div
                key={item.phase}
                className="rounded-md border border-[#27272A] bg-[#131315] p-5"
                style={{ borderTopWidth: '2px', borderTopColor: item.accent }}
              >
                <span className="font-mono text-[11px]" style={{ color: item.accent }}>
                  {item.brothers} · {item.price}
                </span>
                <h3 className="mt-2 text-base font-bold">{item.phase}</h3>
                <p className="mt-2 text-xs leading-relaxed text-[#A1A1AA]">{item.summary}</p>
              </div>
            ))}
          </div>

          {/* Built With Four Brothers Showcase */}
          <div className="mt-8 rounded-md border border-[#27272A] bg-[#131315] p-6">
            <div className="flex flex-col justify-between gap-4 md:flex-row md:items-center">
              <div>
                <span className="label-caps text-[#F59E0B]">Built With the Four Brothers · Live Dogfooding</span>
                <h3 className="mt-1.5 text-xl font-bold">Hold Em Towers (Unity 6 · Unity Fellowship Build)</h3>
                <p className="mt-2 max-w-3xl text-sm text-[#A1A1AA]">
                  A roguelike deckbuilder fused with tower defense and Texas Hold ’Em poker. Designed and scoped using
                  W.A.R. &amp; SCOPE backward planning, Fellowship 14-day Critical Path triage, Excalidraw paper
                  prototyping, pure C# <code className="font-mono text-xs">HoldEmTowers.Core</code> EditMode tests, and{' '}
                  <code className="font-mono text-xs">com.unity.pipeline</code> visual reviews.
                </p>
              </div>
              <span className="shrink-0 rounded border border-[#F59E0B]/40 bg-[#F59E0B]/10 px-3 py-1.5 font-mono text-xs text-[#F59E0B]">
                Phase 2 Paper Prototype Active
              </span>
            </div>
          </div>
        </div>
      </section>

      {/* 7. Public API / MCP + Rigor + Safety + IDE Matrix */}
      <section id="mcp-api" className="border-b border-[#27272A] py-16 sm:py-20">
        <div className="mx-auto max-w-6xl px-4 sm:px-6">
          <span className="label-caps text-[#06B6D4]">04 · Customer-Usable Gateway &amp; Guardrails</span>
          <h2 className="mt-2 text-3xl font-bold tracking-tight">Public REST API &amp; Unified MCP Server</h2>
          <p className="mt-2 max-w-2xl text-sm text-[#A1A1AA]">
            Use the Four Brothers locally over stdio or remotely via{' '}
            <code className="font-mono text-xs text-[#FAFAFA]">https://api.skills.gamedesignguru.com/mcp</code>—combining
            deterministic scoping/preflight tools with live Steam &amp; W.A.R. DNA intelligence.
          </p>

          <div className="mt-8 grid gap-6 lg:grid-cols-2">
            {/* Interactive Router Sandbox */}
            <div className="rounded-md border border-[#27272A] bg-[#131315] p-5">
              <div className="flex items-center gap-2">
                <Terminal className="h-4 w-4 text-[#A855F7]" />
                <h3 className="text-sm font-semibold">Interactive Studio Router Preview</h3>
              </div>
              <p className="mt-1 text-xs text-[#A1A1AA]">
                Test how <code className="font-mono text-xs">POST /api/v1/route</code> dispatches prompts without
                loading unused context:
              </p>
              <input
                type="text"
                value={routerPrompt}
                onChange={(e) => setRouterPrompt(e.target.value)}
                className="mt-3 w-full rounded border border-[#27272A] bg-[#030303] px-3 py-2 font-mono text-xs text-[#FAFAFA] focus:border-[#52525B] focus:outline-none"
              />
              <div className="mt-3 rounded border border-[#27272A] bg-[#030303] p-3 font-mono text-xs">
                <div className="text-[#A1A1AA]">
                  dispatched_to:{' '}
                  <span style={{ color: brotherAccentMap[simulatedRoute.dispatched_to] || '#FAFAFA' }}>
                    "{simulatedRoute.dispatched_to}"
                  </span>
                </div>
                <div className="mt-1 text-[#A1A1AA]">
                  recommended_skill: <span className="text-[#10B981]">"{simulatedRoute.recommended_skill}"</span>
                </div>
                <div className="mt-1 text-[#A1A1AA]">
                  skill_path: <span className="text-[#E4E4E7]">"{simulatedRoute.skill_path}"</span>
                </div>
              </div>
            </div>

            {/* Client Config Snippets */}
            <div className="overflow-hidden rounded-md border border-[#27272A] bg-[#030303]">
              <div className="flex flex-wrap items-center justify-between gap-2 border-b border-[#27272A] bg-[#131315] px-3 py-2">
                <div className="flex flex-wrap gap-1.5">
                  {MCP_CLIENT_TABS.map((tab) => (
                    <button
                      key={tab.id}
                      type="button"
                      onClick={() => setMcpTab(tab.id)}
                      className={`rounded px-2 py-1 font-mono text-[11px] transition ${
                        mcpTab === tab.id ? 'bg-[#27272A] text-[#FAFAFA]' : 'text-[#A1A1AA] hover:text-[#FAFAFA]'
                      }`}
                    >
                      {tab.label}
                    </button>
                  ))}
                </div>
                <CopyButton text={activeMcpSnippet.code} />
              </div>
              <pre className="overflow-x-auto p-4 font-mono text-xs leading-relaxed text-[#E4E4E7]">
                <code>{activeMcpSnippet.code}</code>
              </pre>
            </div>
          </div>

          {/* Rigor Modes + Safety Hooks */}
          <div className="mt-10 grid gap-4 md:grid-cols-3">
            {[
              {
                mode: 'minimal (Default)',
                desc: 'One-page design/game-brief.md, collapsed team.size: individual execution, zero ceremonial gate blocks.',
              },
              {
                mode: 'standard (Vertical Slice -> EA)',
                desc: 'Modular per-system GDDs, Architecture Decision Records (ADRs), and lean milestone readiness gates.',
              },
              {
                mode: 'full (Commercial Launch)',
                desc: 'Comprehensive W.A.R./SCOPE docs, director-level gate checks, and full 8-dimension QA regression passes.',
              },
            ].map((r) => (
              <div key={r.mode} className="rounded-md border border-[#27272A] bg-[#131315] p-5">
                <div className="flex items-center gap-2 font-mono text-xs font-semibold text-[#FAFAFA]">
                  <Layers className="h-3.5 w-3.5 text-[#06B6D4]" />
                  {r.mode}
                </div>
                <p className="mt-2 text-xs leading-relaxed text-[#A1A1AA]">{r.desc}</p>
              </div>
            ))}
          </div>

          <div className="mt-6 flex flex-wrap items-center gap-3 rounded-md border border-[#27272A] bg-[#131315] px-4 py-3 text-xs text-[#A1A1AA]">
            <ShieldCheck className="h-4 w-4 text-[#10B981]" />
            <strong className="text-[#FAFAFA]">Deterministic Safety Hooks:</strong>
            <code className="font-mono text-[#E4E4E7]">detect-gaps.sh</code> ·
            <code className="font-mono text-[#E4E4E7]">validate-commit.sh</code> ·
            <code className="font-mono text-[#E4E4E7]">validate-assets.sh</code> ·
            <code className="font-mono text-[#E4E4E7]">pre-compact.sh / post-compact.sh</code> ·
            <code className="font-mono text-[#E4E4E7]">validate-skills.py --strict</code>
          </div>

          {/* IDE Matrix */}
          <div className="mt-8 overflow-x-auto rounded-md border border-[#27272A] bg-[#131315]">
            <table className="w-full text-left text-xs">
              <thead className="border-b border-[#27272A] bg-[#0C0C0E] font-mono text-[11px] text-[#A1A1AA]">
                <tr>
                  <th className="px-4 py-3">AI Coding Agent / IDE</th>
                  <th className="px-4 py-3">Support Level</th>
                  <th className="px-4 py-3">Discovery Mechanism</th>
                  <th className="px-4 py-3">Invocation Style</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-[#27272A] text-[#D4D4D8]">
                <tr>
                  <td className="px-4 py-3 font-semibold text-[#FAFAFA]">Antigravity</td>
                  <td className="px-4 py-3 text-[#10B981]">First-Class</td>
                  <td className="px-4 py-3 font-mono">.agents/skills/ + AGENTS.md</td>
                  <td className="px-4 py-3">Automatic via studio-router or @brother mention</td>
                </tr>
                <tr>
                  <td className="px-4 py-3 font-semibold text-[#FAFAFA]">Claude Code</td>
                  <td className="px-4 py-3 text-[#10B981]">First-Class</td>
                  <td className="px-4 py-3 font-mono">.claude/skills/ + CLAUDE.md (@AGENTS.md)</td>
                  <td className="px-4 py-3">Slash commands (/pitch, /pilot, /profit, /proto)</td>
                </tr>
                <tr>
                  <td className="px-4 py-3 font-semibold text-[#FAFAFA]">Codex</td>
                  <td className="px-4 py-3 text-[#10B981]">First-Class</td>
                  <td className="px-4 py-3 font-mono">AGENTS.md + .agents/skills/ + openai.yaml</td>
                  <td className="px-4 py-3">$skill explicit invocation or implicit routing</td>
                </tr>
                <tr>
                  <td className="px-4 py-3 font-semibold text-[#FAFAFA]">Cursor / Gemini CLI / Copilot</td>
                  <td className="px-4 py-3 text-[#06B6D4]">Supported</td>
                  <td className="px-4 py-3 font-mono">Open SKILL.md (agentskills.io)</td>
                  <td className="px-4 py-3">Native skill discovery</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </section>

      {/* 8. FAQ & Attribution Footer */}
      <section id="faq" className="py-16 sm:py-20">
        <div className="mx-auto max-w-4xl px-4 sm:px-6">
          <span className="label-caps text-[#F59E0B]">05 · Solo-Dev FAQ</span>
          <h2 className="mt-2 text-3xl font-bold tracking-tight">Common Questions</h2>

          <div className="mt-8 space-y-3">
            {FAQ_ITEMS.map((item, idx) => {
              const isOpen = openFaq === idx;
              return (
                <div key={item.q} className="rounded-md border border-[#27272A] bg-[#131315]">
                  <button
                    type="button"
                    onClick={() => setOpenFaq(isOpen ? null : idx)}
                    className="flex w-full items-center justify-between gap-4 px-5 py-4 text-left text-sm font-semibold text-[#FAFAFA]"
                  >
                    <span>{item.q}</span>
                    <ChevronDown className={`h-4 w-4 shrink-0 text-[#A1A1AA] transition ${isOpen ? 'rotate-180' : ''}`} />
                  </button>
                  {isOpen && <p className="border-t border-[#27272A] px-5 py-4 text-xs leading-relaxed text-[#A1A1AA] sm:text-sm">{item.a}</p>}
                </div>
              );
            })}
          </div>

          <div className="mt-14 rounded-md border border-[#27272A] bg-[#131315] p-6">
            <div className="flex items-center gap-2 font-mono text-xs text-[#10B981]">
              <Sparkles className="h-3.5 w-3.5" />
              Built on the Shoulders of the Open-Source Game-Dev Agent Community
            </div>
            <p className="mt-2 text-xs leading-relaxed text-[#A1A1AA]">
              Synthesizes and refactors patterns from awesome-gamedev-agent-skills (Apache-2.0), Claude-Code-Game-Studios
              / Codex-Game-Studios, fagemx/gstack-game (MIT), tea-x-random/unity-game-skills (MIT),
              Unity-Technologies/skills, MuharremTozan/unity-agent-skills, Besty0728/Unity-Skills,
              GarrettPetersen/indie-game-marketing-skills, Playgama/gamedev-skills (Apache-2.0), mattpocock/skills,
              Yuki001/game-dev-skills, sethdford/claude-skills, NVlabs/Skill2Env, abagames/agentic-gamedev-skills, BMad
              Game Dev Studio, and Roobyx/awesome-game-design.
            </p>
            <p className="mt-2 text-[11px] text-[#71717A]">
              Licensing Note: All core skills are clean-room authored or derived strictly from permissive Apache-2.0 /
              MIT sources. Zero PolyForm-Noncommercial skill text is redistributed.
            </p>
          </div>
        </div>
      </section>

      <footer className="border-t border-[#27272A] py-8">
        <div className="mx-auto flex max-w-6xl flex-col items-center justify-between gap-4 px-4 text-xs text-[#71717A] sm:flex-row sm:px-6">
          <span>© 2026 Game Design Guru · Four Brothers Framework (Apache-2.0)</span>
          <div className="flex items-center gap-5">
            <a href="https://gamedesignguru.com" target="_blank" rel="noreferrer" className="hover:text-[#FAFAFA]">
              gamedesignguru.com
            </a>
            <a href="https://emaillists.my" target="_blank" rel="noreferrer" className="hover:text-[#FAFAFA]">
              emaillists.my
            </a>
            <a
              href="https://github.com/gamedesignguru/game-design-skills"
              target="_blank"
              rel="noreferrer"
              className="hover:text-[#FAFAFA]"
            >
              GitHub
            </a>
          </div>
        </div>
      </footer>

      {/* Skill Detail Modal */}
      {selectedSkill && (
        <div
          className="fixed inset-0 z-50 flex items-center justify-center bg-black/75 p-4 backdrop-blur-sm"
          onClick={() => setSelectedSkill(null)}
        >
          <div
            className="max-h-[85vh] w-full max-w-xl overflow-y-auto rounded-md border border-[#27272A] bg-[#18181B] p-6"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-start justify-between gap-4">
              <div>
                <span
                  className="rounded px-2 py-0.5 font-mono text-[10px] font-semibold uppercase"
                  style={{
                    backgroundColor: `${brotherAccentMap[selectedSkill.brother] || '#FAFAFA'}20`,
                    color: brotherAccentMap[selectedSkill.brother] || '#FAFAFA',
                  }}
                >
                  {selectedSkill.brother} · {selectedSkill.layer}
                </span>
                <h3 className="mt-2 font-mono text-lg font-bold text-[#FAFAFA]">{selectedSkill.name}</h3>
              </div>
              <button
                type="button"
                onClick={() => setSelectedSkill(null)}
                className="rounded border border-[#27272A] p-1 text-[#A1A1AA] hover:text-[#FAFAFA]"
              >
                <X className="h-4 w-4" />
              </button>
            </div>

            <p className="mt-3 text-sm leading-relaxed text-[#D4D4D8]">{selectedSkill.description}</p>

            <div className="mt-4 space-y-3 text-xs">
              <div>
                <span className="label-caps text-[#A1A1AA]">Canonical File</span>
                <p className="mt-1 font-mono text-[#E4E4E7]">{selectedSkill.path}</p>
              </div>
              {selectedSkill.triggers.length > 0 && (
                <div>
                  <span className="label-caps text-[#A1A1AA]">Triggers</span>
                  <div className="mt-1 flex flex-wrap gap-1.5">
                    {selectedSkill.triggers.map((t) => (
                      <span key={t} className="rounded border border-[#27272A] bg-[#09090B] px-2 py-0.5 font-mono">
                        {t}
                      </span>
                    ))}
                  </div>
                </div>
              )}
              {selectedSkill.negative_triggers.length > 0 && (
                <div>
                  <span className="label-caps text-[#A1A1AA]">Hands Off / Negative Boundaries</span>
                  <ul className="mt-1 list-disc space-y-1 pl-4 text-[#A1A1AA]">
                    {selectedSkill.negative_triggers.map((n) => (
                      <li key={n}>{n}</li>
                    ))}
                  </ul>
                </div>
              )}
              {selectedSkill.mcp_tools.length > 0 && (
                <div>
                  <span className="label-caps text-[#06B6D4]">Linked MCP Tools</span>
                  <p className="mt-1 font-mono text-[#06B6D4]">{selectedSkill.mcp_tools.join(', ')}</p>
                </div>
              )}
              <div className="rounded border border-[#27272A] bg-[#030303] p-3">
                <div className="mb-1 flex items-center justify-between">
                  <span className="label-caps text-[#A1A1AA]">Quick Invocation</span>
                  <CopyButton
                    text={`@${selectedSkill.brother} use ${selectedSkill.name} on my project`}
                    label="Copy Prompt"
                  />
                </div>
                <code className="font-mono text-xs text-[#E4E4E7]">
                  @{selectedSkill.brother} use {selectedSkill.name} on my project
                </code>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
