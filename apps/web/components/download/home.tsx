import Link from "next/link";
import Image from "next/image";
import { ProductShell } from "./site";
import type { Installer } from "@/lib/download";

export function ProductHome({ installer }: { installer: Installer | null }) {
  return <ProductShell>
    <section className="product-hero simple-hero"><p className="product-kicker">Furnace Studio</p><h1>Your model.<br/><em>One local workspace.</em></h1><p className="product-lede">Connect your model to a free infrastructure starter kit.<br className="desktop-break"/> Serve, evaluate and monitor supported models, all in one place.</p><div className="hero-actions"><Link prefetch={false} className="download-primary" href="/start">Try It</Link><Link prefetch={false} className="simple-text-link" href="/demo">See how it works</Link></div><p className="hero-note">Free local kit. Your machine. No account required.</p></section>
    <section className="simple-preview" aria-label="Furnace Studio preview"><div className="preview-frame"><div className="window-bar"><span>Furnace Studio</span><span>Actual interface · recorded preview</span></div><Image unoptimized loading="eager" fetchPriority="high" src="/product/researcher-home.png" alt="Furnace Studio researcher workspace. Actual source-preview capture with test metadata, no inference shown." width={1440} height={1130}/></div><p>Everything around your model, in one workspace. <Link prefetch={false} href="/demo">Watch the real model journey</Link></p></section>
    <section className="simple-workflow" aria-labelledby="workflow-title"><p className="product-kicker">Less setup. More research.</p><h2 id="workflow-title">Bring the model.<br/>Build on a foundation.</h2><div className="simple-steps">{[
      ["Connect.","Inspect your project and export its free kit. Choose a supported recipe, your Python adapter or an existing local server."],
      ["Run.","Use Studio to prepare and start a local service, with explicit approvals and container isolation for managed models."],
      ["Understand.","Evaluate your model. Inspect health and logs. Recover from a failed run and compare what changed."],
    ].map(([title,text])=><article key={title}><h3>{title}</h3><p>{text}</p></article>)}</div><Link prefetch={false} className="simple-text-link" href="/researchers">Explore model compatibility</Link></section>
    <section className="simple-next"><h2>Give your model<br/><em>a place to run.</em></h2><p>Start with the free kit and local Studio.</p><Link prefetch={false} className="download-primary" href="/start">{installer ? "Get Furnace Studio" : "Try It"}</Link><p className="simple-note">Furnace-operated hosting is coming later. <Link prefetch={false} href="/pricing">See pricing</Link></p></section>
  </ProductShell>;
}

