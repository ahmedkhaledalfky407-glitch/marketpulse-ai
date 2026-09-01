from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image, KeepTogether

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parents[4] / 'output' / 'pdf'
OUT.mkdir(parents=True, exist_ok=True)
PDF = OUT / 'Instacart_Final_Project_Documentation.pdf'

GREEN = colors.HexColor('#003B1F')
BRIGHT = colors.HexColor('#0AAD0A')
ORANGE = colors.HexColor('#FF7009')
MINT = colors.HexColor('#EFF9EC')
INK = colors.HexColor('#193126')
MUTED = colors.HexColor('#61736A')
LINE = colors.HexColor('#DCE8DE')

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='CoverTitle', parent=styles['Title'], fontName='Helvetica-Bold', fontSize=30, leading=35, textColor=GREEN, alignment=TA_LEFT, spaceAfter=12))
styles.add(ParagraphStyle(name='CoverSub', parent=styles['Normal'], fontSize=13, leading=19, textColor=MUTED, spaceAfter=22))
styles.add(ParagraphStyle(name='H1x', parent=styles['Heading1'], fontName='Helvetica-Bold', fontSize=20, leading=24, textColor=GREEN, spaceBefore=6, spaceAfter=10))
styles.add(ParagraphStyle(name='H2x', parent=styles['Heading2'], fontName='Helvetica-Bold', fontSize=13, leading=17, textColor=GREEN, spaceBefore=9, spaceAfter=6))
styles.add(ParagraphStyle(name='Bodyx', parent=styles['BodyText'], fontSize=9.5, leading=14, textColor=INK, spaceAfter=7))
styles.add(ParagraphStyle(name='Smallx', parent=styles['BodyText'], fontSize=8, leading=11, textColor=MUTED, spaceAfter=4))
styles.add(ParagraphStyle(name='Callout', parent=styles['BodyText'], fontSize=10, leading=15, textColor=GREEN, backColor=MINT, borderColor=LINE, borderWidth=.5, borderPadding=9, spaceBefore=7, spaceAfter=10))

def P(text, style='Bodyx'):
    return Paragraph(text, styles[style])

def table(data, widths=None, header=True):
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0, hAlign='LEFT')
    cmds = [('VALIGN',(0,0),(-1,-1),'TOP'), ('GRID',(0,0),(-1,-1),.35,LINE), ('LEFTPADDING',(0,0),(-1,-1),6), ('RIGHTPADDING',(0,0),(-1,-1),6), ('TOPPADDING',(0,0),(-1,-1),5), ('BOTTOMPADDING',(0,0),(-1,-1),5)]
    if header: cmds += [('BACKGROUND',(0,0),(-1,0),GREEN), ('TEXTCOLOR',(0,0),(-1,0),colors.white), ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold')]
    for r in range(1 if header else 0, len(data)):
        if r % 2: cmds.append(('BACKGROUND',(0,r),(-1,r),colors.HexColor('#F7FBF6')))
    t.setStyle(TableStyle(cmds)); return t

def footer(canvas, doc):
    canvas.saveState(); canvas.setStrokeColor(LINE); canvas.line(18*mm, 14*mm, 192*mm, 14*mm)
    canvas.setFont('Helvetica', 7.5); canvas.setFillColor(MUTED); canvas.drawString(18*mm, 9*mm, 'MarketPulse | Instacart Final Documentation | August 2026')
    canvas.drawRightString(192*mm, 9*mm, f'Page {doc.page}'); canvas.restoreState()

story=[]
story += [Spacer(1,22*mm), P('Instacart Recommendation Intelligence', 'CoverTitle'), P('Final project documentation | CRISP-DM Phases 01-08 and local deployment Phase 09', 'CoverSub')]
story += [Table([[P('MARKETPULSE', 'H2x'), P('STATUS', 'H2x')],[P('Customer and merchandising analytics platform'), P('Validated offline foundation; local serving demo active')]], colWidths=[95*mm,75*mm], style=TableStyle([('BACKGROUND',(0,0),(-1,-1),MINT),('BOX',(0,0),(-1,-1),.6,LINE),('INNERGRID',(0,0),(-1,-1),.3,LINE),('VALIGN',(0,0),(-1,-1),'TOP'),('PADDING',(0,0),(-1,-1),10)])), Spacer(1,35*mm), P('Purpose', 'H2x'), P('This document consolidates the complete Instacart journey: business framing, data validation, preparation, exploration, statistical validation, machine learning, hybrid recommendation research, business insights, and the current local deployment. It is intended for executives, product teams, data professionals, and evaluators.', 'CoverSub'), PageBreak()]

story += [P('1. Executive summary','H1x'), P('The project converts Instacart grocery behavior into a recommendation capability focused on two complementary customer jobs: quickly repeating habitual purchases and discovering relevant products. The work follows CRISP-DM and uses the public Instacart dataset. The analytical foundation is complete and reproducible. The browser console and FastAPI service run locally with returning-customer, new-customer, discovery, cross-sell, and combined recommendation surfaces.', 'Bodyx'), P('The most important evidence is behavioral: 3,421,083 orders, 206,209 customers, 49,688 products, and 33.8 million line items. Reordering is strong and predictable, while affinity signals provide a discovery layer. Gradient Boosting and the light hybrid prototype outperform popularity and history baselines on the temporal prior-to-train evaluation.', 'Callout'), P('Scope guardrail: the source data contains no prices, revenue, delivery performance, substitutions, ratings, reviews, demographics, or inventory. The system therefore makes behavioral recommendation claims only. Product visuals in the UI are category illustrations, not catalog images.', 'Bodyx')]

story += [P('2. Phase-by-phase delivery','H1x')]
phase_rows=[[P('Phase','Smallx'),P('Purpose','Smallx'),P('Delivered evidence','Smallx'),P('Status','Smallx')],
[P('01 Business understanding'),P('Translate business needs into measurable questions and guardrails'),P('12 approved questions; scope excludes price and revenue claims'),P('Complete')],
[P('02 Data understanding'),P('Profile structure, semantics, integrity, and missingness'),P('Six raw files validated; zero orphans, duplicates, or invalid values'),P('Complete')],
[P('03 Data preparation'),P('Create reproducible analysis-ready tables'),P('Seven Parquet tables; row counts preserved; lineage documented'),P('Complete')],
[P('04 EDA'),P('Describe demand, timing, baskets, customers, and reorder behavior'),P('59.0% reorder; median basket 8; median interval 7 days'),P('Complete')],
[P('05 Advanced analytics'),P('Validate findings and establish affinity and recommendation baselines'),P('12/12 hypotheses; 377 robust affinity rules; history HR@10 0.847'),P('Complete')],
[P('06 Machine learning'),P('Predict next-order products from prior history'),P('HGB HR@10 0.988; NDCG@10 0.784; PR-AUC 0.70'),P('Complete')],
[P('07 Hybrid recommender'),P('Combine history, ALS, Product2Vec, and HGB signals'),P('Light 20K prototype HR@10 0.985; unseen HR@10 0.785'),P('Light prototype')],
[P('08 Business insights'),P('Turn evidence into decisions and experiment ideas'),P('Reorder, discovery, merchandising, and measurement playbook'),P('Complete')],
[P('09 Deployment'),P('Expose the capability through API and shopper UI'),P('FastAPI + local frontend + smoke test + prepared prior data'),P('Local active')]]
story += [table(phase_rows,[28*mm,42*mm,78*mm,25*mm]), Spacer(1,6), P('The phase reports are retained in their original folders under domains/instacart and provide the detailed notebooks, charts, metrics, model cards, and validation artifacts.', 'Smallx'), PageBreak()]

story += [P('3. Data foundation and preparation','H1x'), P('The raw inventory contains aisles, departments, products, orders, prior line items, and train line items. The prior-to-train split is temporal: prior history is used to build features and the next order is used as ground truth. This prevents future information from leaking into the recommendation features.', 'Bodyx')]
data_rows=[[P('Measure','Smallx'),P('Verified value','Smallx'),P('Use in system','Smallx')],[P('Orders'),P('3,421,083'),P('Cadence, basket, and customer history')],[P('Customers'),P('206,209'),P('Returning-customer personalization')],[P('Products'),P('49,688'),P('Catalog and candidate generation')],[P('Departments / aisles'),P('21 / 134'),P('Taxonomy and merchandising views')],[P('Prior line items'),P('32,434,489'),P('Serving history and feature generation')],[P('Train line items'),P('1,384,617'),P('Temporal evaluation target')],[P('All line items'),P('33,819,106'),P('Complete prepared reference')]]
story += [table(data_rows,[45*mm,42*mm,86*mm]), P('Preparation controls','H2x'), P('Prepared Parquet outputs preserve all input rows, retain documented first-order missingness, normalize schemas and dtypes, and maintain referential integrity. The regenerated prior and all tables are available under 03_data_preparation/data/. A duplicate check and temporal separation check were run for the serving foundation.', 'Bodyx'), P('Operational data note: the local API prefers prepared_order_products_prior.parquet when it is present. This is the correct history source for customer recommendations.', 'Callout'), PageBreak()]

story += [P('4. Analytical findings','H1x'), P('Phase 04 and Phase 05 establish the behavioral signals used by the recommender and the business roadmap.', 'Bodyx')]
findings=[[P('Signal','Smallx'),P('Finding','Smallx'),P('Decision implication','Smallx')],[P('Demand concentration'),P('Top 100 products account for 23.1% of line items; the catalog still has a 49,688-product long tail.'),P('Use popularity for cold start, but preserve long-tail discovery.')],[P('Reorder behavior'),P('Overall reorder rate is 59.0%; dairy and eggs 67.0%, beverages 65.4%, produce 65.1%.'),P('Prioritize replenishment UX for high-repeat departments.')],[P('Customer cadence'),P('Median customer has 10 orders; median inter-purchase interval is 7 days; 73.3% of intervals are at most 14 days.'),P('Time reminders and reorder surfaces around real cadence.')],[P('Basket composition'),P('Produce contributes 29.2% of line items; dairy and eggs 16.7%; snacks 8.9%.'),P('Merchandising should use department-aware shelf and bundle logic.')],[P('Affinity'),P('377 robust rules were validated; Greek-yogurt family lift is about 37 and sparkling-water lift about 13.'),P('Use affinity as a discovery and cross-sell layer, not as the only recommender.')],[P('Statistical validation'),P('All 12 approved hypotheses rejected at FDR below 0.05; effect sizes distinguish practical impact.'),P('Treat the findings as evidence-backed, not anecdotal.')]]
story += [table(findings,[31*mm,76*mm,66*mm]), PageBreak()]

story += [P('5. Recommendation and ML results','H1x'), P('The evaluation uses a temporal prior-to-train split. The customer history is available at recommendation time; the next order provides the held-out target. Metrics are ranking metrics, not business revenue metrics.', 'Bodyx')]
metrics=[[P('Method','Smallx'),P('Precision@10','Smallx'),P('Recall@10','Smallx'),P('NDCG@10','Smallx'),P('HitRate@10','Smallx')],[P('Global popular'),P('0.073'),P('0.070'),P('0.098'),P('0.459')],[P('History reorder'),P('0.269'),P('0.322'),P('0.391'),P('0.850')],[P('Discovery baseline'),P('0.011'),P('0.012'),P('0.013'),P('0.099')],[P('Logistic Regression'),P('0.283'),P('0.363'),P('0.399'),P('0.903')],[P('Gradient Boosting'),P('0.549'),P('0.633'),P('0.784'),P('0.988')],[P('Hybrid light prototype'),P('-'),P('-'),P('0.767'),P('0.985')]]
story += [table(metrics,[45*mm,30*mm,30*mm,30*mm,35*mm]), P('Interpretation','H2x'), P('Gradient Boosting is the strongest reorder ranker in Phase 06. Phase 07 adds ALS and Product2Vec signals to improve unseen-product discovery while retaining high overall hit rate. The hybrid metric is from a light 20K-sample prototype and should not be presented as the final production benchmark until the full candidate pipeline is activated and re-evaluated.', 'Bodyx'), P('Serving honesty','H2x'), P('The current local service returns customer-specific recommendations from prepared history and the validated ranker. ALS and embedding fields remain fallback values in serving, as documented in REAL_RECOMMENDATION_PLAN.md. Full ALS and Product2Vec candidate activation is a production increment, not a completed claim.', 'Callout'), PageBreak()]

story += [P('6. Current deployment and user experience','H1x'), P('The deployment slice contains a FastAPI backend, a dependency-free browser frontend, model loading and readiness checks, prepared data regeneration, CORS configuration, Docker support, Render Blueprint configuration, and a repeatable smoke test.', 'Bodyx')]
deploy=[[P('Component','Smallx'),P('Current behavior','Smallx'),P('Evidence / location','Smallx')],[P('API'),P('Health, model info, recommend, customer recommendations, new-customer recommendations, product search'),P('09_deployment/backend/app/main.py')],[P('Data service'),P('Prefers prepared prior history; supports customer and product snapshots'),P('09_deployment/backend/app/data_service.py')],[P('Frontend'),P('Returning and new shopper views, All picks, search, add-to-basket feedback, product category visuals'),P('09_deployment/frontend/')],[P('Model'),P('Startup-loaded hybrid ranker with feature-contract checks'),P('07_recommendation_system/hybrid_ranker.pkl')],[P('Verification'),P('Health check, CORS, recommendation request, UI origin checks'),P('09_deployment/smoke_test.ps1')],[P('Local URLs'),P('API 127.0.0.1:8088; UI 127.0.0.1:5174 in the validated local session'),P('README and current local run')]]
story += [table(deploy,[32*mm,85*mm,53*mm]), P('UI design intent','H2x'), P('The UI deliberately separates returning shoppers from new shoppers. Returning customers can switch among all picks, reorder, discovery, and pairs. New shoppers receive popularity-based starter recommendations. The interface uses Instacart-inspired green and orange accents, friendly copy, category visuals, and immediate add feedback.', 'Bodyx'), PageBreak()]

story += [P('7. Target production architecture','H1x'), P('The production path should connect the validated ranking logic to durable customer, catalog, event, and model infrastructure.', 'Bodyx'), P('Order database or event stream -> feature pipeline -> candidate generation -> hybrid ranker -> business filters and explanations -> recommendation API -> shopper application', 'Callout')]
arch=[[P('Layer','Smallx'),P('Production responsibility','Smallx'),P('Recommended control','Smallx')],[P('Data'),P('Orders, products, customers, and catalog state'),P('PostgreSQL, schema checks, freshness checks, backups')],[P('Features'),P('Customer, product, and customer-product features from history only'),P('Feature contract, leakage tests, versioned snapshots')],[P('Candidates'),P('History, ALS, Product2Vec, popularity, and catalog filters'),P('Deduplication, availability, latency budget')],[P('Ranking'),P('Hybrid HGB score with business rules'),P('Model registry, checksum, calibration, regression tests')],[P('Serving'),P('Reorder, discovery, cross-sell, basket recommendations'),P('Authentication, rate limiting, caching, tracing')],[P('Learning'),P('Impressions, clicks, add-to-cart, purchase, dismissal'),P('Event quality, delayed labels, A/B assignment')]]
story += [table(arch,[31*mm,79*mm,60*mm]), PageBreak()]

story += [P('8. Production readiness gaps and roadmap','H1x'), P('The project has a strong analytical and local serving foundation. It is not yet a live production deployment. The following increments close that gap.', 'Bodyx')]
road=[[P('Priority','Smallx'),P('Work item','Smallx'),P('Acceptance evidence','Smallx')],[P('P0'),P('Activate real ALS and Product2Vec candidate generation'),P('Real scores in features; full-candidate temporal benchmark passes')],[P('P0'),P('Add catalog metadata and real product images'),P('Price, size, availability, brand, and image freshness contracts')],[P('P0'),P('Persist recommendation requests and events'),P('PostgreSQL tables, event schema, replay test')],[P('P1'),P('Add Redis caching and batch jobs'),P('p50/p95 latency and cache hit dashboards')],[P('P1'),P('Authentication, rate limiting, structured logs, tracing'),P('Security and operational test suite')],[P('P1'),P('CI/CD, staging, canary, rollback'),P('Automated build, smoke, regression, and rollback evidence')],[P('P2'),P('A/B testing and retraining/drift monitoring'),P('Experiment results, model registry, drift alerts')]]
story += [table(road,[22*mm,86*mm,62*mm]), P('Definition of done','H2x'), P('A production release is ready when the complete hybrid pipeline uses real ALS and embeddings, every response contains valid available products, temporal leakage tests pass, p95 latency meets the agreed SLA, events are persisted, model artifacts are versioned, and a canary rollback has been rehearsed.', 'Callout'), PageBreak()]

story += [P('9. Local runbook and verification','H1x'), P('Backend:', 'H2x'), P('From domains/instacart/09_deployment/backend, install requirements, set PYTHONPATH to the backend folder, and run uvicorn app.main:app on the configured API port. The validated local session used port 8088.', 'Bodyx'), P('Frontend:', 'H2x'), P('Serve domains/instacart/09_deployment/frontend with Python http.server. The validated local session used port 5174. Open the UI, select a returning or new shopper view, test All picks, search for a product, and add an item to the basket.', 'Bodyx'), P('Smoke test:', 'H2x'), P('Run smoke_test.ps1 with the API URL and UI origin. Confirm /health reports model_ready and snapshot_ready, product search returns catalog records, recommendation endpoints return valid product IDs, and the UI origin is accepted by CORS.', 'Bodyx'), P('Operational note:', 'H2x'), P('The deployment README still describes the original example ports and local setup. Use the actual configured port values from the current session or environment variables when running the service.', 'Callout')]

story += [P('10. Final conclusion','H1x'), P('Instacart is a complete end-to-end recommendation case study with a defensible CRISP-DM trail. The project moves from business questions to validated data, reproducible preparation, evidence-backed behavioral insights, temporal ML evaluation, a hybrid discovery prototype, and a usable local recommendation console. Its strongest proven value is helping habitual shoppers reorder quickly while creating a measurable path to personalized discovery.', 'Bodyx'), P('The next decisive step is production hardening: activate the complete hybrid candidate pipeline, connect a real catalog and event store, and validate latency and online behavior through controlled experiments. Until then, the local deployment should be described as a validated prototype and serving foundation rather than a live production application.', 'Callout'), Spacer(1,10), P('Source materials inspected: Executive_Report_Instacart_Phase01.pdf through Executive_Report_Instacart_Phase08.pdf, phase notebooks and artifacts, 09_deployment/README.md, 09_deployment/REAL_RECOMMENDATION_PLAN.md, and current backend/frontend implementation.', 'Smallx')]

doc=SimpleDocTemplate(str(PDF), pagesize=A4, rightMargin=18*mm, leftMargin=18*mm, topMargin=16*mm, bottomMargin=20*mm, title='Instacart Final Project Documentation', author='MarketPulse')
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(PDF)
