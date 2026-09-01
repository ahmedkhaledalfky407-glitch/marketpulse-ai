import { FormEvent, useEffect, useMemo, useState } from 'react';
import {
  Activity, ArrowRight, BarChart3, BriefcaseBusiness, CalendarDays, Check, ChevronRight,
  CircleAlert, Clock3, FileUp, Mail, Megaphone, Phone, Plus, RefreshCw, Search, Sparkles,
  Target, TrendingUp, Upload, UserPlus, Users, X
} from 'lucide-react';
import {
  CartesianGrid, Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis
} from 'recharts';

type Pulse = {
  product: string;
  total_mqls: number;
  closed_won: number;
  not_converted: number;
  conversion_rate: number;
  model_roc_auc: number;
  recommendation: string;
  definition: string;
  source_performance: Channel[];
  monthly_trend: { month: string; leads: number; conversion_rate: number }[];
  timing: {
    best_month: Timing;
    best_day: Timing;
  };
};

type Channel = {
  source: string;
  channel_type: 'paid' | 'owned_or_organic';
  leads: number;
  closed_won: number;
  conversion_rate: number;
  share_of_leads: number;
};

type Timing = { label: string; leads: number; conversion_rate: number };

type Prediction = {
  origin: string;
  campaign_date: string;
  planned_leads: number;
  predicted_conversion_rate: number;
  expected_conversions: number;
  route: string;
  model_used: string;
  note: string;
};

type CreatedLead = {
  id: number;
  mql_id: string;
  display_name: string;
  origin: string;
  conversion_score: number;
  priority: string;
  next_best_action: string;
};

type CRMLead = CreatedLead & {
  email?: string;
  phone?: string;
  owner?: string;
  status: string;
  engagement_score: number;
  priority_score: number;
  first_contact_date: string;
  updated_at: string;
};

const CHANNELS = ['paid_search', 'organic_search', 'social', 'email', 'referral', 'direct_traffic', 'display', 'unknown'];
const today = new Date().toISOString().slice(0, 10);

async function api<T>(url: string, options?: RequestInit): Promise<T> {
  const response = await fetch(url, options);
  const body = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(body.detail || 'Something went wrong. Please try again.');
  return body;
}

const label = (value: string) => value.replaceAll('_', ' ').replace(/\b\w/g, c => c.toUpperCase());
const percent = (value: number) => `${Number(value).toFixed(2)}%`;

function Loader() {
  return <main className="loading-screen"><RefreshCw className="spin"/><strong>Loading Marketing Funnel…</strong></main>;
}

function MetricCard({ icon: Icon, label: title, value, detail, tone = 'teal' }: { icon: typeof Users; label: string; value: string; detail: string; tone?: string }) {
  return <article className="metric-card">
    <span className={`metric-icon ${tone}`}><Icon/></span>
    <div><span>{title}</span><strong>{value}</strong><small>{detail}</small></div>
  </article>;
}

function AddLeadModal({ close, saved }: { close: () => void; saved: (lead: CreatedLead) => void }) {
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');
  const [form, setForm] = useState({
    name: '', email: '', phone: '', owner: '', origin: 'paid_search', landing_page_id: 'unknown', first_contact_date: today
  });
  const change = (key: string, value: string) => setForm(current => ({ ...current, [key]: value }));
  const submit = async (event: FormEvent) => {
    event.preventDefault(); setBusy(true); setError('');
    try {
      const lead = await api<CreatedLead>('/api/leads', {
        method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(form)
      });
      saved(lead);
    } catch (err) { setError((err as Error).message); }
    finally { setBusy(false); }
  };
  return <div className="modal-backdrop" role="presentation" onMouseDown={e => e.target === e.currentTarget && close()}>
    <section className="modal-card" role="dialog" aria-modal="true" aria-labelledby="add-lead-title">
      <div className="modal-head">
        <div><span className="eyebrow">MODEL-POWERED LEAD ENTRY</span><h2 id="add-lead-title">Add a marketing lead</h2><p>Save the lead and score its conversion probability instantly.</p></div>
        <button className="icon-btn" onClick={close} aria-label="Close"><X/></button>
      </div>
      <form onSubmit={submit} className="lead-form">
        <label className="wide">Lead / business name <input required minLength={2} value={form.name} onChange={e => change('name', e.target.value)} placeholder="Example Store"/></label>
        <label>Email <input type="email" value={form.email} onChange={e => change('email', e.target.value)} placeholder="owner@example.com"/></label>
        <label>Phone <input value={form.phone} onChange={e => change('phone', e.target.value)} placeholder="+20 100 000 0000"/></label>
        <label>Acquisition channel <select value={form.origin} onChange={e => change('origin', e.target.value)}>{CHANNELS.map(x => <option key={x} value={x}>{label(x)}</option>)}</select></label>
        <label>First contact date <input required type="date" value={form.first_contact_date} onChange={e => change('first_contact_date', e.target.value)}/></label>
        <label>Landing page ID <input required value={form.landing_page_id} onChange={e => change('landing_page_id', e.target.value)}/></label>
        <label>Owner <input value={form.owner} onChange={e => change('owner', e.target.value)} placeholder="Marketing team"/></label>
        {error && <div className="form-error wide"><CircleAlert/>{error}</div>}
        <div className="modal-actions wide"><button type="button" className="button secondary" onClick={close}>Cancel</button><button className="button primary" disabled={busy}>{busy ? <RefreshCw className="spin"/> : <UserPlus/>}{busy ? 'Scoring & saving…' : 'Add lead & score'}</button></div>
      </form>
    </section>
  </div>;
}

function CampaignSimulator() {
  const [form, setForm] = useState({ origin: 'paid_search', landing_page_id: 'unknown', campaign_date: today, planned_leads: 1000 });
  const [result, setResult] = useState<Prediction>();
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');
  const submit = async (event: FormEvent) => {
    event.preventDefault(); setBusy(true); setError('');
    try {
      setResult(await api<Prediction>('/api/marketing/predict', {
        method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(form)
      }));
    } catch (err) { setError((err as Error).message); }
    finally { setBusy(false); }
  };
  return <section className="panel simulator" id="simulator">
    <div className="panel-title"><div><span className="eyebrow">LIVE MODEL</span><h2>Campaign conversion simulator</h2><p>Change the channel, timing, landing page, and planned leads.</p></div><span className="model-live"><i/> Model connected</span></div>
    <div className="simulator-body">
      <form onSubmit={submit} className="campaign-form">
        <label>Advertising channel<select value={form.origin} onChange={e => setForm({ ...form, origin: e.target.value })}>{CHANNELS.map(x => <option key={x} value={x}>{label(x)}</option>)}</select></label>
        <label>Campaign date<input type="date" required value={form.campaign_date} onChange={e => setForm({ ...form, campaign_date: e.target.value })}/></label>
        <label>Landing page ID<input required value={form.landing_page_id} onChange={e => setForm({ ...form, landing_page_id: e.target.value })}/></label>
        <label>Planned leads<input type="number" min="1" max="100000" required value={form.planned_leads} onChange={e => setForm({ ...form, planned_leads: Number(e.target.value) })}/></label>
        {error && <div className="form-error"><CircleAlert/>{error}</div>}
        <button className="button primary predict-btn" disabled={busy}>{busy ? <RefreshCw className="spin"/> : <Sparkles/>}{busy ? 'Running model…' : 'Predict conversion'}</button>
      </form>
      <div className={`prediction-result ${result ? 'ready' : ''}`}>
        {result ? <>
          <span>MODEL-PREDICTED CONVERSION</span>
          <strong>{percent(result.predicted_conversion_rate)}</strong>
          <p>≈ <b>{result.expected_conversions}</b> expected conversions from {result.planned_leads.toLocaleString()} leads</p>
          <div className="result-meta"><span>{label(result.origin)}</span><span>{result.campaign_date}</span><span>{label(result.route)} route</span></div>
          <small>{result.note}</small>
        </> : <><Target/><strong>Ready to predict</strong><p>Fill the campaign inputs and run the deployed ML pipeline.</p></>}
      </div>
    </div>
  </section>;
}

function ImportPanel() {
  const [file, setFile] = useState<File>();
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');
  const [result, setResult] = useState<any>();
  const upload = async () => {
    if (!file) return; setBusy(true); setError('');
    const body = new FormData(); body.append('file', file);
    try { setResult(await api('/api/leads/import', { method: 'POST', body })); }
    catch (err) { setError((err as Error).message); }
    finally { setBusy(false); }
  };
  return <section className="panel import-panel" id="import">
    <div className="panel-title"><div><span className="eyebrow">DATA INPUT</span><h2>Import and analyze leads</h2><p>Upload a lead CSV or the complete Olist marketing dataset.</p></div><FileUp/></div>
    <div className="upload-row">
      <label className="file-picker"><Upload/><span>{file ? file.name : 'Choose a CSV file'}</span><input type="file" accept=".csv,text/csv" onChange={e => { setFile(e.target.files?.[0]); setResult(undefined); }}/></label>
      <button className="button primary" disabled={!file || busy} onClick={upload}>{busy ? <RefreshCw className="spin"/> : <Sparkles/>}{busy ? 'Analyzing…' : 'Validate & analyze'}</button>
    </div>
    {error && <div className="form-error"><CircleAlert/>{error}</div>}
    {result && <div className="import-result"><Check/><div><strong>{result.accepted.toLocaleString()} records analyzed successfully</strong><p>{result.actual_conversion_rate != null ? `Actual conversion: ${result.actual_conversion_rate}% · Average model prediction: ${result.average_predicted_conversion}%` : `${result.high_priority} high priority · ${result.medium_priority} medium · ${result.nurture} nurture`}</p></div></div>}
  </section>;
}

function LeadCRMModal({ initial, close, changed }: { initial: CRMLead; close: () => void; changed: () => void }) {
  const [lead, setLead] = useState(initial);
  const [owner, setOwner] = useState(initial.owner || '');
  const [status, setStatus] = useState(initial.status);
  const [note, setNote] = useState('');
  const [followDate, setFollowDate] = useState(new Date(Date.now() + 86400000).toISOString().slice(0, 10));
  const [busy, setBusy] = useState('');
  const [message, setMessage] = useState('');
  const [error, setError] = useState('');

  const refresh = async () => {
    const latest = await api<CRMLead>(`/api/leads/${lead.id}`);
    setLead(latest); setOwner(latest.owner || ''); setStatus(latest.status); changed();
  };
  const updateLead = async () => {
    setBusy('save'); setError(''); setMessage('');
    try {
      await api(`/api/leads/${lead.id}`, { method: 'PATCH', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ owner: owner || null, status }) });
      await refresh(); setMessage('Lead details saved.');
    } catch (err) { setError((err as Error).message); } finally { setBusy(''); }
  };
  const activity = async (kind: string) => {
    setBusy(kind); setError(''); setMessage('');
    try {
      await api(`/api/leads/${lead.id}/activities`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ kind, note: note || undefined }) });
      setNote(''); await refresh(); setMessage(`${label(kind)} recorded.`);
    } catch (err) { setError((err as Error).message); } finally { setBusy(''); }
  };
  const followup = async () => {
    setBusy('followup'); setError(''); setMessage('');
    try {
      const due = new Date(`${followDate}T09:00:00`).toISOString();
      await api(`/api/leads/${lead.id}/followups`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ due_at: due, note: note || 'Sales follow-up' }) });
      setNote(''); await refresh(); setMessage('Follow-up scheduled.');
    } catch (err) { setError((err as Error).message); } finally { setBusy(''); }
  };

  return <div className="modal-backdrop" role="presentation" onMouseDown={e => e.target === e.currentTarget && close()}>
    <section className="modal-card crm-modal" role="dialog" aria-modal="true">
      <div className="modal-head"><div><span className="eyebrow">SALES CRM WORKSPACE</span><h2>{lead.display_name}</h2><p>{lead.mql_id} · {label(lead.origin)}</p></div><button className="icon-btn" onClick={close}><X/></button></div>
      <div className="crm-modal-body">
        <div className="crm-score"><span>MODEL CONVERSION SCORE</span><strong>{percent(lead.conversion_score)}</strong><b className={`priority ${lead.priority}`}>{label(lead.priority)} priority</b><small>{lead.next_best_action}</small></div>
        <div className="contact-strip">{lead.email ? <a href={`mailto:${lead.email}`} onClick={() => void api(`/api/leads/${lead.id}/activities`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ kind: 'email', note: 'Email opened from CRM' }), keepalive: true })}><Mail/>{lead.email}</a> : <span className="disabled-contact"><Mail/>No email</span>}{lead.phone ? <a href={`tel:${lead.phone}`} onClick={() => void api(`/api/leads/${lead.id}/activities`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ kind: 'call', note: 'Call opened from CRM' }), keepalive: true })}><Phone/>{lead.phone}</a> : <span className="disabled-contact"><Phone/>No phone</span>}<span><CalendarDays/>{lead.first_contact_date}</span></div>
        <div className="crm-fields"><label>Sales owner<input value={owner} onChange={e => setOwner(e.target.value)} placeholder="Assign an owner"/></label><label>Pipeline status<select value={status} onChange={e => setStatus(e.target.value)}><option value="new">New</option><option value="contacted">Contacted</option><option value="interested">Interested</option><option value="nurture">Nurture</option><option value="not_interested">Not interested</option><option value="converted">Converted</option></select></label><button className="button secondary" disabled={!!busy} onClick={updateLead}>{busy === 'save' ? <RefreshCw className="spin"/> : <Check/>}Save owner & status</button></div>
        <label className="crm-note">Interaction note<textarea value={note} onChange={e => setNote(e.target.value)} placeholder="What happened with this lead?"/></label>
        <div className="activity-actions"><button disabled={!!busy} onClick={() => activity('contacted')}><Phone/>Contacted</button><button disabled={!!busy} onClick={() => activity('interested')}><TrendingUp/>Interested</button><button disabled={!!busy} onClick={() => activity('converted')}><Check/>Closed won</button><button disabled={!!busy} onClick={() => activity('nurture')}><Activity/>Nurture</button></div>
        <div className="followup-row"><label>Next follow-up<input type="date" min={today} value={followDate} onChange={e => setFollowDate(e.target.value)}/></label><button className="button primary" disabled={!!busy || !followDate} onClick={followup}>{busy === 'followup' ? <RefreshCw className="spin"/> : <Clock3/>}Schedule follow-up</button></div>
        {message && <div className="form-success"><Check/>{message}</div>}{error && <div className="form-error"><CircleAlert/>{error}</div>}
      </div>
    </section>
  </div>;
}

function SalesCRM({ onAdd }: { onAdd: () => void }) {
  const [leads, setLeads] = useState<CRMLead[]>([]);
  const [total, setTotal] = useState(0);
  const [summary, setSummary] = useState({ high_priority: 0, due_today: 0, overdue: 0, completed_today: 0 });
  const [query, setQuery] = useState('');
  const [status, setStatus] = useState('');
  const [selected, setSelected] = useState<CRMLead>();
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  const load = async () => {
    setLoading(true); setError('');
    try {
      const [listing, queue] = await Promise.all([
        api<{ items: CRMLead[]; total: number }>(`/api/leads?q=${encodeURIComponent(query)}&status=${encodeURIComponent(status)}&limit=50`),
        api<{ summary: typeof summary }>('/api/work-queue?limit=50')
      ]);
      setLeads(listing.items); setTotal(listing.total); setSummary(queue.summary);
    } catch (err) { setError((err as Error).message); } finally { setLoading(false); }
  };
  useEffect(() => { const timer = setTimeout(load, 250); return () => clearTimeout(timer); }, [query, status]);

  return <section className="sales-section" id="sales-crm">
    <div className="sales-heading"><div><span className="eyebrow">MARKETING → SALES HANDOFF</span><h2>Sales CRM</h2><p>Turn model-scored marketing leads into contacted, interested, and Closed Won sellers.</p></div><button className="button primary" onClick={onAdd}><Plus/>Add sales lead</button></div>
    <div className="crm-kpis"><MetricCard icon={Users} label="CRM leads" value={total.toLocaleString()} detail="Matching current filter"/><MetricCard icon={Target} label="High priority" value={summary.high_priority.toLocaleString()} detail="Top current queue" tone="purple"/><MetricCard icon={Clock3} label="Due / overdue" value={`${summary.due_today} / ${summary.overdue}`} detail="Follow-up workload" tone="blue"/><MetricCard icon={Check} label="Completed today" value={summary.completed_today.toLocaleString()} detail="Won or disqualified" tone="green"/></div>
    <article className="panel crm-panel">
      <div className="crm-toolbar"><div className="crm-search"><Search/><input value={query} onChange={e => setQuery(e.target.value)} placeholder="Search lead ID, name, email, or phone…"/></div><select value={status} onChange={e => setStatus(e.target.value)}><option value="">All pipeline statuses</option><option value="new">New</option><option value="contacted">Contacted</option><option value="interested">Interested</option><option value="nurture">Nurture</option><option value="not_interested">Not interested</option><option value="converted">Converted</option></select><button className="button secondary" onClick={load}><RefreshCw className={loading ? 'spin' : ''}/>Refresh</button></div>
      {error ? <div className="crm-empty"><CircleAlert/><strong>CRM could not load</strong><p>{error}</p></div> : loading ? <div className="crm-empty"><RefreshCw className="spin"/><strong>Loading sales pipeline…</strong></div> : !leads.length ? <div className="crm-empty"><Users/><strong>No leads found</strong><p>Change the search or add a new lead.</p></div> : <div className="crm-table-wrap"><table className="crm-table"><thead><tr><th>Lead</th><th>Contact</th><th>Channel</th><th>Model score</th><th>Priority</th><th>Engagement</th><th>Status</th><th>Owner</th><th>Next action</th></tr></thead><tbody>{leads.map(lead => <tr key={lead.id} onClick={() => setSelected(lead)}><td><strong>{lead.display_name}</strong><small>{lead.email || lead.mql_id}</small></td><td><div className="quick-contact">{lead.phone ? <a href={`tel:${lead.phone}`} title={`Call ${lead.phone}`} aria-label={`Call ${lead.display_name}`} onClick={event => { event.stopPropagation(); void api(`/api/leads/${lead.id}/activities`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ kind: 'call', note: 'Call opened from CRM list' }), keepalive: true }); }}><Phone/></a> : <span title="No phone number"><Phone/></span>}{lead.email ? <a href={`mailto:${lead.email}`} title={`Email ${lead.email}`} aria-label={`Email ${lead.display_name}`} onClick={event => { event.stopPropagation(); void api(`/api/leads/${lead.id}/activities`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ kind: 'email', note: 'Email opened from CRM list' }), keepalive: true }); }}><Mail/></a> : <span title="No email address"><Mail/></span>}</div></td><td>{label(lead.origin)}</td><td><b className="score-pill">{percent(lead.conversion_score)}</b></td><td><b className={`priority ${lead.priority}`}>{label(lead.priority)}</b><small>{lead.priority_score}</small></td><td>{lead.engagement_score}</td><td><b className={`status ${lead.status}`}>{label(lead.status)}</b></td><td>{lead.owner || <span className="muted">Unassigned</span>}</td><td><strong>{lead.next_best_action}</strong></td></tr>)}</tbody></table></div>}
    </article>
    {selected && <LeadCRMModal initial={selected} close={() => setSelected(undefined)} changed={load}/>} 
  </section>;
}

function MarketingPage({ pulse, onAdd }: { pulse: Pulse; onAdd: () => void }) {
  const maxRate = useMemo(() => Math.max(...pulse.source_performance.map(x => x.conversion_rate), 1), [pulse]);
  return <>
    <header className="topbar"><div><span className="eyebrow">MARKETING PERFORMANCE</span><h1>Marketing Funnel</h1><p>Ads, acquisition channels, conversion rate, and timing — powered by the deployed model.</p></div><button className="button primary" onClick={onAdd}><Plus/>Add lead</button></header>
    <section className="hero"><div><span className="verified"><i/> VERIFIED HISTORICAL RESULT</span><p>Lead-to-won conversion rate</p><strong>{percent(pulse.conversion_rate)}</strong><small>{pulse.definition}</small></div><div className="funnel-numbers"><div><span>Marketing qualified leads</span><b>{pulse.total_mqls.toLocaleString()}</b></div><ChevronRight/><div><span>Closed won sellers</span><b>{pulse.closed_won.toLocaleString()}</b></div></div></section>
    <section className="metrics-grid"><MetricCard icon={Users} label="Total MQLs" value={pulse.total_mqls.toLocaleString()} detail="Verified dataset"/><MetricCard icon={Check} label="Closed won" value={pulse.closed_won.toLocaleString()} detail="Actual outcomes" tone="green"/><MetricCard icon={TrendingUp} label="Actual conversion" value={percent(pulse.conversion_rate)} detail="Closed won / MQLs" tone="blue"/><MetricCard icon={Activity} label="Model ROC–AUC" value={pulse.model_roc_auc.toFixed(3)} detail="Predictive performance" tone="purple"/></section>
    <div className="recommendation"><Sparkles/><div><span>RECOMMENDED MARKETING ACTION</span><strong>{pulse.recommendation}</strong></div><button className="link-button" onClick={() => document.getElementById('simulator')?.scrollIntoView({ behavior: 'smooth' })}>Test a campaign <ArrowRight/></button></div>
    <section className="dashboard-grid">
      <article className="panel channels-panel"><div className="panel-title"><div><span className="eyebrow">ADS & CHANNELS</span><h2>Conversion by acquisition channel</h2><p>Actual Closed Won results from the verified dataset.</p></div><Megaphone/></div><div className="channel-table"><div className="channel-head"><span>Channel</span><span>MQLs</span><span>Won</span><span>Conversion</span></div>{pulse.source_performance.map(channel => <div className="channel-row" key={channel.source}><div><strong>{label(channel.source)}</strong><small className={channel.channel_type === 'paid' ? 'paid-tag' : ''}>{channel.channel_type === 'paid' ? 'PAID / ADS' : 'ORGANIC / OWNED'}</small></div><span>{channel.leads.toLocaleString()}</span><span>{channel.closed_won.toLocaleString()}</span><div className="rate-cell"><strong>{percent(channel.conversion_rate)}</strong><i><b style={{ width: `${channel.conversion_rate / maxRate * 100}%` }}/></i></div></div>)}</div></article>
      <article className="panel timing-panel"><div className="panel-title"><div><span className="eyebrow">TIME PERFORMANCE</span><h2>When conversion happens</h2><p>Historical rate through the acquisition period.</p></div><Clock3/></div><div className="timing-cards"><div><CalendarDays/><span>Best month<strong>{pulse.timing.best_month.label}</strong><small>{percent(pulse.timing.best_month.conversion_rate)} conversion · {pulse.timing.best_month.leads.toLocaleString()} leads</small></span></div><div><Clock3/><span>Best weekday<strong>{pulse.timing.best_day.label}</strong><small>{percent(pulse.timing.best_day.conversion_rate)} conversion · {pulse.timing.best_day.leads.toLocaleString()} leads</small></span></div></div><div className="chart"><ResponsiveContainer width="100%" height={255}><LineChart data={pulse.monthly_trend}><CartesianGrid stroke="#e8eef2" vertical={false}/><XAxis dataKey="month" tick={{ fontSize: 10 }} axisLine={false}/><YAxis tickFormatter={v => `${v}%`} tick={{ fontSize: 10 }} axisLine={false}/><Tooltip formatter={v => [`${v}%`, 'Conversion rate']}/><Line type="monotone" dataKey="conversion_rate" stroke="#0aa193" strokeWidth={3} dot={{ fill: '#0aa193', r: 3 }}/></LineChart></ResponsiveContainer></div></article>
    </section>
    <CampaignSimulator/><ImportPanel/>
    <footer><span>Marketing Funnel</span><p>Actual results and model predictions are clearly separated. Outcome fields are excluded from model inputs.</p></footer>
  </>;
}

function App() {
  const getPage = () => location.hash === '#/sales' ? 'sales' : 'marketing';
  const [page, setPage] = useState<'marketing' | 'sales'>(getPage());
  const [pulse, setPulse] = useState<Pulse>();
  const [error, setError] = useState('');
  const [addOpen, setAddOpen] = useState(false);
  const [created, setCreated] = useState<CreatedLead>();
  const [crmVersion, setCrmVersion] = useState(0);
  useEffect(() => { const route = () => { setPage(getPage()); window.scrollTo(0, 0); }; addEventListener('hashchange', route); return () => removeEventListener('hashchange', route); }, []);
  useEffect(() => { api<Pulse>('/api/marketing-pulse').then(setPulse).catch(err => setError(err.message)); }, []);
  const openAdd = () => { setCreated(undefined); setAddOpen(true); };
  return <div className="app-shell">
    <aside className="sidebar"><div className="brand"><span><Activity/></span><div><strong>Marketing</strong><b>Funnel</b></div></div><nav><a className={page === 'marketing' ? 'active' : ''} href="#/marketing"><BarChart3/>Marketing Funnel</a><a className={page === 'sales' ? 'active' : ''} href="#/sales"><BriefcaseBusiness/>Sales CRM</a></nav><div className="side-note"><span>MF</span><div><strong>Olist Growth</strong><small>Growth workspace</small></div></div></aside>
    <main className={`content page-${page}`}>
      {created && <div className="success-banner"><Check/><div><strong>{created.display_name} was added and scored</strong><p>{created.mql_id} · {percent(created.conversion_score)} model probability · Next: {created.next_best_action}</p></div><button className="icon-btn" onClick={() => setCreated(undefined)}><X/></button></div>}
      {page === 'sales' ? <SalesCRM key={crmVersion} onAdd={openAdd}/> : error ? <main className="loading-screen error"><CircleAlert/><h1>Marketing Funnel could not load</h1><p>{error}</p><button className="button primary" onClick={() => location.reload()}>Try again</button></main> : pulse ? <MarketingPage pulse={pulse} onAdd={openAdd}/> : <Loader/>}
    </main>
    {addOpen && <AddLeadModal close={() => setAddOpen(false)} saved={lead => { setCreated(lead); setCrmVersion(x => x + 1); setAddOpen(false); location.hash = '/sales'; }}/>} 
  </div>;
}

export default App;
