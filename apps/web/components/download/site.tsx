"use client";

import Link from "next/link";
import { useState, useSyncExternalStore } from "react";
import { platformFor, type Installer } from "@/lib/download";
import Image from "next/image";
import "./site.css";

const subscribe = () => () => {};
const repo = "https://github.com/dilipna/Furnace4LLM";
export function ProductShell({ children }: { children: React.ReactNode }) {
  return <div className="download-site" data-theme="dark">
    <a className="product-skip" href="#product-main">Skip to content</a>
    <header className="product-header"><Link prefetch={false} href="/" className="product-logo" aria-label="Furnace home"><span aria-hidden="true">F</span> Furnace</Link>
      <nav aria-label="Main navigation"><Link prefetch={false} href="/demo">Tour</Link><Link prefetch={false} href="/docs">Docs</Link><Link prefetch={false} href="/pricing">Pricing</Link><Link prefetch={false} href="/support">Support</Link></nav>
      <Link prefetch={false} className="header-cta" href="/start">Get started</Link>
    </header>
    <main id="product-main">{children}</main>
    <footer className="product-footer"><div><Link prefetch={false} href="/" className="product-logo"><span aria-hidden="true">F</span> Furnace</Link><p>Infrastructure for model researchers.</p><small>Local application preview · no account required</small></div>
      <div><strong>Product</strong><Link prefetch={false} href="/start">Getting started</Link><Link prefetch={false} href="/releases">Releases & checksums</Link><Link prefetch={false} href="/faq">FAQ</Link></div>
      <div><strong>Project</strong><Link prefetch={false} href="/about">About</Link><Link prefetch={false} href="/security">Security</Link><a href={repo}>Source on GitHub</a><Link prefetch={false} href="/researchers">Model compatibility</Link><Link prefetch={false} href="/earlier-work">Earlier work</Link></div>
      <div><strong>Policies</strong><Link prefetch={false} href="/privacy">Privacy policy · draft</Link><Link prefetch={false} href="/terms">Terms · draft</Link><Link prefetch={false} href="/support">Contact & support</Link></div>
    </footer>
  </div>;
}

export function DownloadButton({ installer }: { installer: Installer | null }) {
  const platform = useSyncExternalStore(subscribe, () => platformFor(navigator.userAgent), () => "windows" as const);
  const windows = platform === "windows";
  return <div className="download-block" id="download">
    {installer ? <a className="download-primary" href={windows ? (installer.download_url ?? "/downloads/" + installer.file) : "#platforms"} download={windows || undefined} onClick={windows ? undefined : () => document.getElementById("platforms")?.setAttribute("open", "")}>{windows ? "Download Furnace" : "See download options"}</a>
      : <Link prefetch={false} className="download-primary" href="/releases">Installer build status </Link>}
    <p className="download-caption">{installer ? `Windows x64 · ${installer.version} · ${(installer.bytes / 1048576).toFixed(1)} MiB · ${installer.signed ? "Signed" : "Unsigned preview"}` : "Windows installer preview · no public release yet"}</p>
    {installer && <details className="checksum"><summary>Version, build date & SHA-256</summary><dl><dt>Version</dt><dd>{installer.version}</dd>{installer.published_at && <><dt>Released (UTC)</dt><dd>{installer.published_at}</dd></>}<dt>Built (UTC)</dt><dd>{installer.built_at}</dd><dt>Source</dt><dd>{installer.commit}</dd><dt>SHA-256</dt><dd data-testid="checksum">{installer.sha256}</dd></dl><Link prefetch={false} href="/releases">How to verify this download</Link></details>}
    <details className="platform-options" id="platforms"><summary>Other platforms & requirements</summary>{installer && <p><a href={(installer.download_url ?? "/downloads/" + installer.file)} download>Download for Windows x64</a></p>}<p>Windows x64 is the installer target. Model runs have been recorded on Windows 11 with Docker Desktop. CPU works; NVIDIA is optional.</p><p>macOS and Linux: installer previews not built or verified. <a href={repo + "/blob/main/docs/operations/release-procedure.md"}>Source-based setup</a></p><p>No fixed universal RAM/disk promise: choose a recipe and review its memory, image and weight sizes. <Link prefetch={false} href="/start">See requirements.</Link></p></details>
  </div>;
}

const workflow = [
  { title: "Serve", label: "An isolated home for your model", description: "Use a pinned recipe, your Python adapter or an existing local server. Preparation and launch require your approval in Studio.", lines: ["Pinned image + verified weights", "Non-root container · internal network", "Health checks + bounded requests"] },
  { title: "Evaluate", label: "See what actually works", description: "Run your cases against the connected model. Keep incorrect answers and interrupted attempts visible, tied to the configuration that produced them.", lines: ["Your cases + explicit scoring rules", "Configuration-bound run records", "Rule scores are not semantic quality"] },
  { title: "Recover", label: "A restart with evidence", description: "Inspect a failed run, explicitly restart the model, then compare the outputs. A repeatable answer can still be wrong.", lines: ["Interrupted attempts stay recorded", "Explicit restart + health refresh", "Compare outputs across launches"] },
];

function InfrastructureMap() {
  const [selected, setSelected] = useState(0);
  const step = workflow[selected];
  return <div className="infra-map">
    <div className="map-top"><span>FURNACE / LOCAL INFRASTRUCTURE</span><span>WORKFLOW EXPLORER</span></div>
    <div className="core-field" aria-hidden="true"><div className="core-orbit orbit-one"/><div className="core-orbit orbit-two"/><div className="model-core"><span>F</span></div><span className="map-node node-top">YOUR MODEL</span><span className="map-node node-left">EVALUATIONS</span><span className="map-node node-right">ISOLATION</span><span className="map-node node-bottom">LOGS + RECOVERY</span></div>
    <div className="workflow-tabs" role="group" aria-label="Explore the infrastructure workflow">{workflow.map((item,index)=><button key={item.title} aria-pressed={selected===index} onClick={()=>setSelected(index)}>{item.title}</button>)}</div>
    <div className="workflow-content" aria-live="polite"><h2>{step.label}</h2><p>{step.description}</p><ul>{step.lines.map(line=><li key={line}>{line}</li>)}</ul></div>
    <p className="map-caption">Interactive explanation. No model runs in this browser.</p>
  </div>;
}

export function ProductHome({ installer }: { installer: Installer | null }) {
  return <ProductShell>
    <section className="product-hero neon-hero"><div className="hero-copy"><p className="product-kicker">MODEL RESEARCH, MEET INFRASTRUCTURE.</p><h1>You build the model.<br/><em>Give it a foundation.</em></h1><p className="product-lede">Connect your model. Get a free infrastructure starter kit. Bring serving, security controls, evaluations, logs and recovery into one local workspace.</p><div className="hero-actions"><Link prefetch={false} className="download-primary" href="/demo">Explore the recorded tour</Link><Link prefetch={false} className="product-secondary" href="/start">Get the starter kit</Link></div><p className="hero-note">Free kit + local Studio. Managed service proposed at $20/month — coming later.</p><div className="hero-boundary"><span>YOUR MACHINE</span><span>YOUR WEIGHTS</span><span>NO ACCOUNT REQUIRED</span></div></div><InfrastructureMap/></section>
    <section className="capability-strip" aria-label="Infrastructure capabilities">{["Isolated serving","Weight verification","Evaluations","Health + logs","Crash recovery"].map(x=><span key={x}>{x}</span>)}</section>
    <section className="product-features workflow-section"><div className="section-intro"><p className="product-kicker">A WORKSPACE AROUND YOUR MODEL</p><h2>From model files.<br/><em>To an evaluated local service.</em></h2><p>Start with what you already have. Keep the decisions that run code or download weights in your hands.</p></div><div className="journey-grid">{[
      ["Inspect","Bring your project","Review model files and configuration without loading weights or importing your code. Export a starter kit for your project."],
      ["Connect","Choose how it runs","Prepare a supported pinned recipe, integrate your Python adapter or connect a server you already operate. Compatibility is explicit."],
      ["Operate","Keep the evidence","Try inference, run evaluations and inspect health, logs and recovery. Failed answers and interrupted runs remain visible."],
    ].map(([tag,title,text])=><article key={tag}><span className="journey-tag">{tag}</span><h3>{title}</h3><p>{text}</p></article>)}</div></section>
    <section className="proof-section"><div className="proof-copy"><p className="product-kicker">INSIDE THE ACTUAL APPLICATION</p><h2>A real workspace.<br/>A clear boundary.</h2><p>Studio runs on your computer. This public website is a recorded, read-only introduction: it cannot access your model or start a container.</p><Link prefetch={false} className="product-secondary" href="/demo">Walk through the recorded journey</Link><p className="proof-caption">Image: actual source-preview capture with test metadata. No model inference in this image.</p></div><div className="studio-window"><div className="window-bar"><span>FURNACE STUDIO</span><span>RECORDED · NOT LIVE</span></div><Image unoptimized src="/product/researcher-home.png" alt="Actual Furnace researcher workspace source preview with test metadata; no model inference" width={1440} height={1130}/></div></section>
    <section className="evidence-section"><div className="section-intro"><p className="product-kicker">EVIDENCE YOU CAN INSPECT</p><h2>Two architectures.<br/>Results with the failures included.</h2><p>Historical local trials on Windows 11 + Docker Desktop. CPU and NVIDIA GPU records are linked; these are not new executions by this website.</p></div><div className="evidence-links"><a href={repo+"/blob/main/docs/product/real-model-validation.md"}>Qwen + Granite validation records</a><a href={repo+"/blob/main/docs/product/model-comparison.md"}>Model comparison and negative results</a></div><div className="evidence-note"><span>REPRODUCIBILITY ≠ CORRECTNESS</span><p>Matching outputs do not prove good answers. Rule scores test declared expectations; they do not certify general quality or prompt-injection resistance.</p></div></section>
    <section className="comparison" aria-labelledby="plans-title"><div className="section-intro"><p className="product-kicker">START LOCAL. DELEGATE OPERATIONS LATER.</p><h2 id="plans-title">The kit is free.<br/>The managed service is a proposal.</h2></div><div className="offering-grid"><article><span className="journey-tag">LOCAL MVP</span><h3>Starter kit + Studio</h3><p className="plan-price">Free</p><p>Project inspection, kit export, supported local serving, evaluations, logs and recovery. You supply the machine.</p><DownloadButton installer={installer}/></article><article><span className="journey-tag">COMING LATER</span><h3>Furnace-operated infrastructure</h3><p className="plan-price">$20<span>/month · proposed</span></p><p>Furnace would operate the infrastructure on customer or Furnace compute. Scope and compute limits remain a proposal. No hosted provisioning, accounts or billing today.</p><Link prefetch={false} className="product-secondary" href="/pricing">Read the proposal</Link></article></div></section>
    <section className="product-next"><p className="product-kicker">BUILD THE MODEL. KNOW HOW IT RUNS.</p><h2>Give your research<br/><em>a place to run.</em></h2><p>Start with compatibility and the free local workflow. The document assistant is one example application built on this infrastructure.</p><div><Link prefetch={false} className="download-primary" href="/start">Start with your model</Link><Link prefetch={false} href="/researchers">Check model compatibility</Link><Link prefetch={false} href="/examples/documents">See the example application</Link></div></section>
  </ProductShell>;
}

export function DocPage({ title, eyebrow = "FURNACE GUIDE", children }: { title: string; eyebrow?: string; children: React.ReactNode }) {
  return <ProductShell><article className="product-doc"><p className="product-kicker">{eyebrow}</p><h1>{title}</h1>{children}</article></ProductShell>;
}
