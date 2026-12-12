"""
Script to generate:
1. Valid editable .drawio XML files for:
   - System Architecture
   - ML Pipeline Architecture
   - Database ER Architecture
   - API Service Architecture
2. High-resolution matching PNG architecture diagrams for LaTeX inclusion.
"""

import os
import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from pathlib import Path

# Directories
PROJECT_ROOT = Path(r"C:\Users\cherr\Downloads\ecommerce-sentiment-analysis")
DOCS_DIR = PROJECT_ROOT / "docs"
CHAPTERS_DIR = PROJECT_ROOT / "AI&DS Internship Report Template" / "Chapters"
DOCS_DIR.mkdir(parents=True, exist_ok=True)
CHAPTERS_DIR.mkdir(parents=True, exist_ok=True)

# -------------------------------------------------------------
# 1. DRAW.IO XML GENERATORS
# -------------------------------------------------------------

def build_drawio_system_architecture():
    return """<?xml version="1.0" encoding="UTF-8"?>
<mxfile host="app.diagrams.net" modified="2026-11-24T12:00:00.000Z" agent="Antigravity" version="22.0.0" type="device">
  <diagram id="sys-arch" name="End-to-End System Architecture">
    <mxGraphModel dx="1200" dy="700" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1169" pageHeight="827" background="#ffffff" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
        
        <!-- Group: Data Ingestion -->
        <mxCell id="g1" value="Data Layer &amp; Ingestion" style="swimlane;whiteSpace=wrap;html=1;fillColor=#E1F5FE;strokeColor=#0288D1;fontStyle=1;fontSize=14;" vertex="1" parent="1">
          <mxGeometry x="40" y="80" width="220" height="480" as="geometry" />
        </mxCell>
        <mxCell id="n1" value="Raw CSV Dataset&#xa;(Womens E-Commerce&#xa;Clothing Reviews&#xa;22,640 records)" style="shape=cylinder3;whiteSpace=wrap;html=1;boundedLbl=1;backgroundOutline=1;size=15;fillColor=#FFFFFF;strokeColor=#0288D1;" vertex="1" parent="g1">
          <mxGeometry x="30" y="60" width="160" height="90" as="geometry" />
        </mxCell>
        <mxCell id="n2" value="Data Cleaning &amp;&#xa;Validation (clean.py)&#xa;Null imputation &amp;&#xa;Class Derivation" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#0288D1;" vertex="1" parent="g1">
          <mxGeometry x="30" y="200" width="160" height="70" as="geometry" />
        </mxCell>
        <mxCell id="n3" value="Stratified Split&#xa;70% Train (15,848)&#xa;15% Val (3,396)&#xa;15% Test (3,396)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#0288D1;" vertex="1" parent="g1">
          <mxGeometry x="30" y="320" width="160" height="80" as="geometry" />
        </mxCell>
        <mxCell id="e1" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;" edge="1" parent="g1" source="n1" target="n2">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="e2" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;" edge="1" parent="g1" source="n2" target="n3">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>

        <!-- Group: NLP & ML Pipeline -->
        <mxCell id="g2" value="NLP &amp; Machine Learning Engine" style="swimlane;whiteSpace=wrap;html=1;fillColor=#EDE7F6;strokeColor=#512DA8;fontStyle=1;fontSize=14;" vertex="1" parent="1">
          <mxGeometry x="300" y="80" width="280" height="480" as="geometry" />
        </mxCell>
        <mxCell id="n4" value="Custom TextPreprocessor&#xa;• Lowercase, Contractions&#xa;• Negation Preserving&#xa;• Lemmatization (WordNet)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#512DA8;" vertex="1" parent="g2">
          <mxGeometry x="30" y="60" width="220" height="70" as="geometry" />
        </mxCell>
        <mxCell id="n5" value="Vectorization&#xa;• CountVectorizer (1-2 grams)&#xa;• TF-IDF Vectorizer" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#512DA8;" vertex="1" parent="g2">
          <mxGeometry x="30" y="170" width="220" height="60" as="geometry" />
        </mxCell>
        <mxCell id="n6" value="Hyperparameter Tuning &amp;&#xa;Candidate Evaluation&#xa;(MultinomialNB, LogisticReg,&#xa;RandomForest, HistGradBoost)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#512DA8;" vertex="1" parent="g2">
          <mxGeometry x="30" y="270" width="220" height="80" as="geometry" />
        </mxCell>
        <mxCell id="n7" value="Active Model Artifact&#xa;models/v1.1.0/model.joblib&#xa;Tuned MultinomialNB (α=0.5)&#xa;Test Macro-F1: 0.6602" style="shape=component;whiteSpace=wrap;html=1;fillColor=#D1C4E9;strokeColor=#512DA8;fontStyle=1;" vertex="1" parent="g2">
          <mxGeometry x="30" y="380" width="220" height="70" as="geometry" />
        </mxCell>
        <mxCell id="e3" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;" edge="1" parent="g2" source="n4" target="n5">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="e4" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;" edge="1" parent="g2" source="n5" target="n6">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="e5" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;" edge="1" parent="g2" source="n6" target="n7">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>

        <!-- Group: Storage & Relational Database -->
        <mxCell id="g3" value="Persistence Layer (SQLite)" style="swimlane;whiteSpace=wrap;html=1;fillColor=#E8F5E9;strokeColor=#2E7D32;fontStyle=1;fontSize=14;" vertex="1" parent="1">
          <mxGeometry x="620" y="80" width="240" height="480" as="geometry" />
        </mxCell>
        <mxCell id="n8" value="SQLite Database&#xa;(data/sentiment.db)" style="shape=cylinder3;whiteSpace=wrap;html=1;boundedLbl=1;backgroundOutline=1;size=15;fillColor=#FFFFFF;strokeColor=#2E7D32;" vertex="1" parent="g3">
          <mxGeometry x="40" y="50" width="160" height="80" as="geometry" />
        </mxCell>
        <mxCell id="n9" value="Relational Schema:&#xa;• reviews (22,640 rows)&#xa;• model_runs (registry)&#xa;• predictions (inferences)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#2E7D32;align=left;" vertex="1" parent="g3">
          <mxGeometry x="30" y="170" width="180" height="80" as="geometry" />
        </mxCell>
        <mxCell id="n10" value="7 Relational Views (vw_*):&#xa;• vw_sentiment_summary&#xa;• vw_category_sentiment&#xa;• vw_department_kpis&#xa;• vw_model_metrics" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#2E7D32;align=left;" vertex="1" parent="g3">
          <mxGeometry x="30" y="290" width="180" height="90" as="geometry" />
        </mxCell>
        <mxCell id="n11" value="CSV Exports&#xa;reports/exports/*.csv" style="shape=note;whiteSpace=wrap;html=1;size=14;fillColor=#C8E6C9;strokeColor=#2E7D32;" vertex="1" parent="g3">
          <mxGeometry x="45" y="405" width="150" height="55" as="geometry" />
        </mxCell>

        <!-- Group: Deployment & Insights -->
        <mxCell id="g4" value="Serving &amp; Analytics Layer" style="swimlane;whiteSpace=wrap;html=1;fillColor=#FFF3E0;strokeColor=#EF6C00;fontStyle=1;fontSize=14;" vertex="1" parent="1">
          <mxGeometry x="900" y="80" width="240" height="480" as="geometry" />
        </mxCell>
        <mxCell id="n12" value="Flask REST API&#xa;(Port 5000 / Gunicorn)&#xa;POST /predict&#xa;POST /predict/batch&#xa;GET /health, GET /stats" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFE0B2;strokeColor=#EF6C00;fontStyle=1;" vertex="1" parent="g4">
          <mxGeometry x="25" y="60" width="190" height="90" as="geometry" />
        </mxCell>
        <mxCell id="n13" value="Web Interactive UI&#xa;(http://localhost:5000)&#xa;Real-time scoring demo" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#EF6C00;" vertex="1" parent="g4">
          <mxGeometry x="25" y="190" width="190" height="60" as="geometry" />
        </mxCell>
        <mxCell id="n14" value="Executive Web Dashboard&#xa;(/dashboard)&#xa;4 Pages: Overview, Category,&#xa;Text Insights, Model Monitor" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#EF6C00;" vertex="1" parent="g4">
          <mxGeometry x="25" y="280" width="190" height="80" as="geometry" />
        </mxCell>
        <mxCell id="n15" value="Power BI Desktop&#xa;(reports/sentiment_dashboard.pbix)&#xa;4-Page Analytics Suite" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFE0B2;strokeColor=#EF6C00;fontStyle=1;" vertex="1" parent="g4">
          <mxGeometry x="25" y="390" width="190" height="65" as="geometry" />
        </mxCell>

        <!-- Inter-group Connections -->
        <mxCell id="c1" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeWidth=2;strokeColor=#0288D1;" edge="1" parent="1" source="n3" target="n4">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c2" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeWidth=2;strokeColor=#0288D1;" edge="1" parent="1" source="n2" target="n8">
          <mxGeometry relative="1" as="geometry">
            <Array as="points">
              <mxPoint x="150" y="60" />
              <mxPoint x="740" y="60" />
            </Array>
          </mxGeometry>
        </mxCell>
        <mxCell id="c3" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeWidth=2;strokeColor=#512DA8;" edge="1" parent="1" source="n7" target="n12">
          <mxGeometry relative="1" as="geometry">
            <Array as="points">
              <mxPoint x="440" y="580" />
              <mxPoint x="995" y="580" />
            </Array>
          </mxGeometry>
        </mxCell>
        <mxCell id="c4" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeWidth=2;strokeColor=#2E7D32;" edge="1" parent="1" source="n10" target="n11">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c5" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeWidth=2;strokeColor=#2E7D32;" edge="1" parent="1" source="n11" target="n15">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c6" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeWidth=2;strokeColor=#2E7D32;" edge="1" parent="1" source="n8" target="n14">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>"""

def build_drawio_ml_pipeline():
    return """<?xml version="1.0" encoding="UTF-8"?>
<mxfile host="app.diagrams.net" modified="2026-11-24T12:00:00.000Z" agent="Antigravity" version="22.0.0" type="device">
  <diagram id="ml-pipe" name="Machine Learning Pipeline">
    <mxGraphModel dx="1200" dy="700" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1169" pageHeight="827" background="#ffffff" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
        
        <mxCell id="p1" value="1. Data Loading &amp; Target Derivation" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#E3F2FD;strokeColor=#1976D2;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="60" y="60" width="220" height="60" as="geometry" />
        </mxCell>
        <mxCell id="p2" value="Rating 1-2 → Negative&#xa;Rating 3 → Neutral&#xa;Rating 4-5 → Positive" style="shape=note;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#1976D2;" vertex="1" parent="1">
          <mxGeometry x="75" y="150" width="190" height="60" as="geometry" />
        </mxCell>
        
        <mxCell id="p3" value="2. Stratified Partitioning&#xa;70% Train (15,848)&#xa;15% Val (3,396)&#xa;15% Test (3,396)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#E8F5E9;strokeColor=#388E3C;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="340" y="60" width="220" height="60" as="geometry" />
        </mxCell>
        
        <mxCell id="p4" value="3. Text Preprocessing (Custom Transformer)&#xa;• Lowercase &amp; Unicode normalization&#xa;• Contraction expansion (didn't → did not)&#xa;• Negation retention (not, no, never)&#xa;• NLTK Tokenization &amp; WordNet Lemmatizer" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFF3E0;strokeColor=#F57C00;fontStyle=1;align=left;" vertex="1" parent="1">
          <mxGeometry x="620" y="50" width="280" height="85" as="geometry" />
        </mxCell>
        
        <mxCell id="p5" value="4. Feature Extraction Comparison&#xa;• CountVectorizer (Bag-of-Words, 1-2 grams)&#xa;• TfidfVectorizer (Sublinear TF, min_df=2)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#EDE7F6;strokeColor=#7B1FA2;fontStyle=1;align=left;" vertex="1" parent="1">
          <mxGeometry x="620" y="190" width="280" height="70" as="geometry" />
        </mxCell>
        
        <mxCell id="p6" value="5. Model Training &amp; Stratified K-Fold CV&#xa;• Multinomial Naive Bayes (Laplace smoothing)&#xa;• Logistic Regression (L2 penalty, liblinear)&#xa;• Random Forest (100-150 trees, balanced weights)&#xa;• HistGradientBoostingClassifier (via SVD)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FCE4EC;strokeColor=#C2185B;fontStyle=1;align=left;" vertex="1" parent="1">
          <mxGeometry x="620" y="310" width="280" height="90" as="geometry" />
        </mxCell>
        
        <mxCell id="p7" value="6. Evaluation &amp; Selection Gate&#xa;Gate 1: Val Macro-F1 &gt;= 0.65 (Passed: 0.6595)&#xa;Gate 2: Minority Recall &gt;= 0.30 (Passed: 0.6039)&#xa;Gate 3: Beats Baseline (+0.0065 Macro-F1)&#xa;Selection: Tuned MultinomialNB Winner" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#E0F2F1;strokeColor=#00796B;fontStyle=1;align=left;" vertex="1" parent="1">
          <mxGeometry x="270" y="310" width="290" height="90" as="geometry" />
        </mxCell>
        
        <mxCell id="p8" value="7. Final Test Set Evaluation &amp; Serialization&#xa;• Test Macro-F1: 0.6602, Test Accuracy: 0.8289&#xa;• Export Pipeline to models/v1.1.0/model.joblib (2.77MB)&#xa;• Register metadata &amp; metrics in SQLite model_runs" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFF9C4;strokeColor=#FBC02D;fontStyle=1;align=left;" vertex="1" parent="1">
          <mxGeometry x="270" y="440" width="310" height="90" as="geometry" />
        </mxCell>

        <!-- Edges -->
        <mxCell id="e_p1" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeWidth=2;" edge="1" parent="1" source="p1" target="p3" />
        <mxCell id="e_p2" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeWidth=1;dashed=1;" edge="1" parent="1" source="p1" target="p2" />
        <mxCell id="e_p3" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeWidth=2;" edge="1" parent="1" source="p3" target="p4" />
        <mxCell id="e_p4" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeWidth=2;" edge="1" parent="1" source="p4" target="p5" />
        <mxCell id="e_p5" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeWidth=2;" edge="1" parent="1" source="p5" target="p6" />
        <mxCell id="e_p6" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeWidth=2;" edge="1" parent="1" source="p6" target="p7" />
        <mxCell id="e_p7" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeWidth=2;" edge="1" parent="1" source="p7" target="p8" />
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>"""

def build_drawio_database_er():
    return """<?xml version="1.0" encoding="UTF-8"?>
<mxfile host="app.diagrams.net" modified="2026-11-24T12:00:00.000Z" agent="Antigravity" version="22.0.0" type="device">
  <diagram id="db-er" name="Database Relational Schema &amp; Views">
    <mxGraphModel dx="1200" dy="700" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1169" pageHeight="827" background="#ffffff" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
        
        <!-- Entity: reviews -->
        <mxCell id="t1" value="TABLE: reviews" style="swimlane;fontStyle=1;align=center;verticalAlign=top;childLayout=stackLayout;horizontal=1;startSize=26;horizontalStack=0;resizeParent=1;resizeParentMax=0;resizeLast=0;collapsible=1;marginBottom=0;fillColor=#BBDEFB;strokeColor=#1976D2;" vertex="1" parent="1">
          <mxGeometry x="50" y="60" width="240" height="230" as="geometry" />
        </mxCell>
        <mxCell id="c1_1" value="PK id : INTEGER" style="text;strokeColor=none;fillColor=none;align=left;verticalAlign=top;spacingLeft=4;spacingRight=4;overflow=hidden;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontStyle=1;" vertex="1" parent="t1">
          <mxGeometry y="26" width="240" height="26" as="geometry" />
        </mxCell>
        <mxCell id="c1_2" value="clothing_id : INTEGER" style="text;strokeColor=none;fillColor=none;align=left;verticalAlign=top;spacingLeft=4;spacingRight=4;overflow=hidden;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;" vertex="1" parent="t1">
          <mxGeometry y="52" width="240" height="26" as="geometry" />
        </mxCell>
        <mxCell id="c1_3" value="age : INTEGER" style="text;strokeColor=none;fillColor=none;align=left;verticalAlign=top;spacingLeft=4;spacingRight=4;overflow=hidden;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;" vertex="1" parent="t1">
          <mxGeometry y="78" width="240" height="26" as="geometry" />
        </mxCell>
        <mxCell id="c1_4" value="title : TEXT" style="text;strokeColor=none;fillColor=none;align=left;verticalAlign=top;spacingLeft=4;spacingRight=4;overflow=hidden;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;" vertex="1" parent="t1">
          <mxGeometry y="104" width="240" height="26" as="geometry" />
        </mxCell>
        <mxCell id="c1_5" value="review_text : TEXT NOT NULL" style="text;strokeColor=none;fillColor=none;align=left;verticalAlign=top;spacingLeft=4;spacingRight=4;overflow=hidden;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;" vertex="1" parent="t1">
          <mxGeometry y="130" width="240" height="26" as="geometry" />
        </mxCell>
        <mxCell id="c1_6" value="rating : INTEGER CHECK (1..5)" style="text;strokeColor=none;fillColor=none;align=left;verticalAlign=top;spacingLeft=4;spacingRight=4;overflow=hidden;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;" vertex="1" parent="t1">
          <mxGeometry y="156" width="240" height="26" as="geometry" />
        </mxCell>
        <mxCell id="c1_7" value="sentiment_label : TEXT (neg/neu/pos)" style="text;strokeColor=none;fillColor=none;align=left;verticalAlign=top;spacingLeft=4;spacingRight=4;overflow=hidden;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;" vertex="1" parent="t1">
          <mxGeometry y="182" width="240" height="26" as="geometry" />
        </mxCell>
        <mxCell id="c1_8" value="department / class : TEXT" style="text;strokeColor=none;fillColor=none;align=left;verticalAlign=top;spacingLeft=4;spacingRight=4;overflow=hidden;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;" vertex="1" parent="t1">
          <mxGeometry y="208" width="240" height="22" as="geometry" />
        </mxCell>

        <!-- Entity: model_runs -->
        <mxCell id="t2" value="TABLE: model_runs" style="swimlane;fontStyle=1;align=center;verticalAlign=top;childLayout=stackLayout;horizontal=1;startSize=26;horizontalStack=0;resizeParent=1;resizeParentMax=0;resizeLast=0;collapsible=1;marginBottom=0;fillColor=#C8E6C9;strokeColor=#388E3C;" vertex="1" parent="1">
          <mxGeometry x="400" y="60" width="260" height="204" as="geometry" />
        </mxCell>
        <mxCell id="c2_1" value="PK model_version : TEXT (e.g. v1.1.0)" style="text;strokeColor=none;fillColor=none;align=left;verticalAlign=top;spacingLeft=4;spacingRight=4;overflow=hidden;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontStyle=1;" vertex="1" parent="t2">
          <mxGeometry y="26" width="260" height="26" as="geometry" />
        </mxCell>
        <mxCell id="c2_2" value="algorithm : TEXT NOT NULL" style="text;strokeColor=none;fillColor=none;align=left;verticalAlign=top;spacingLeft=4;spacingRight=4;overflow=hidden;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;" vertex="1" parent="t2">
          <mxGeometry y="52" width="260" height="26" as="geometry" />
        </mxCell>
        <mxCell id="c2_3" value="trained_at : TIMESTAMP" style="text;strokeColor=none;fillColor=none;align=left;verticalAlign=top;spacingLeft=4;spacingRight=4;overflow=hidden;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;" vertex="1" parent="t2">
          <mxGeometry y="78" width="260" height="26" as="geometry" />
        </mxCell>
        <mxCell id="c2_4" value="parameters_json : TEXT" style="text;strokeColor=none;fillColor=none;align=left;verticalAlign=top;spacingLeft=4;spacingRight=4;overflow=hidden;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;" vertex="1" parent="t2">
          <mxGeometry y="104" width="260" height="26" as="geometry" />
        </mxCell>
        <mxCell id="c2_5" value="metrics_json : TEXT" style="text;strokeColor=none;fillColor=none;align=left;verticalAlign=top;spacingLeft=4;spacingRight=4;overflow=hidden;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;" vertex="1" parent="t2">
          <mxGeometry y="130" width="260" height="26" as="geometry" />
        </mxCell>
        <mxCell id="c2_6" value="is_active : BOOLEAN DEFAULT 0" style="text;strokeColor=none;fillColor=none;align=left;verticalAlign=top;spacingLeft=4;spacingRight=4;overflow=hidden;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;" vertex="1" parent="t2">
          <mxGeometry y="156" width="260" height="26" as="geometry" />
        </mxCell>
        <mxCell id="c2_7" value="artifact_path : TEXT" style="text;strokeColor=none;fillColor=none;align=left;verticalAlign=top;spacingLeft=4;spacingRight=4;overflow=hidden;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;" vertex="1" parent="t2">
          <mxGeometry y="182" width="260" height="22" as="geometry" />
        </mxCell>

        <!-- Entity: predictions -->
        <mxCell id="t3" value="TABLE: predictions" style="swimlane;fontStyle=1;align=center;verticalAlign=top;childLayout=stackLayout;horizontal=1;startSize=26;horizontalStack=0;resizeParent=1;resizeParentMax=0;resizeLast=0;collapsible=1;marginBottom=0;fillColor=#FFE0B2;strokeColor=#F57C00;" vertex="1" parent="1">
          <mxGeometry x="220" y="360" width="270" height="204" as="geometry" />
        </mxCell>
        <mxCell id="c3_1" value="PK id : INTEGER" style="text;strokeColor=none;fillColor=none;align=left;verticalAlign=top;spacingLeft=4;spacingRight=4;overflow=hidden;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontStyle=1;" vertex="1" parent="t3">
          <mxGeometry y="26" width="270" height="26" as="geometry" />
        </mxCell>
        <mxCell id="c3_2" value="FK review_id : INTEGER REFERENCES reviews(id)" style="text;strokeColor=none;fillColor=none;align=left;verticalAlign=top;spacingLeft=4;spacingRight=4;overflow=hidden;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;" vertex="1" parent="t3">
          <mxGeometry y="52" width="270" height="26" as="geometry" />
        </mxCell>
        <mxCell id="c3_3" value="FK model_version : TEXT REFERENCES model_runs" style="text;strokeColor=none;fillColor=none;align=left;verticalAlign=top;spacingLeft=4;spacingRight=4;overflow=hidden;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;" vertex="1" parent="t3">
          <mxGeometry y="78" width="270" height="26" as="geometry" />
        </mxCell>
        <mxCell id="c3_4" value="predicted_label : TEXT" style="text;strokeColor=none;fillColor=none;align=left;verticalAlign=top;spacingLeft=4;spacingRight=4;overflow=hidden;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;" vertex="1" parent="t3">
          <mxGeometry y="104" width="270" height="26" as="geometry" />
        </mxCell>
        <mxCell id="c3_5" value="confidence : REAL (0.0 .. 1.0)" style="text;strokeColor=none;fillColor=none;align=left;verticalAlign=top;spacingLeft=4;spacingRight=4;overflow=hidden;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;" vertex="1" parent="t3">
          <mxGeometry y="130" width="270" height="26" as="geometry" />
        </mxCell>
        <mxCell id="c3_6" value="prob_negative / neutral / positive : REAL" style="text;strokeColor=none;fillColor=none;align=left;verticalAlign=top;spacingLeft=4;spacingRight=4;overflow=hidden;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;" vertex="1" parent="t3">
          <mxGeometry y="156" width="270" height="26" as="geometry" />
        </mxCell>
        <mxCell id="c3_7" value="source : TEXT (api / batch) | created_at" style="text;strokeColor=none;fillColor=none;align=left;verticalAlign=top;spacingLeft=4;spacingRight=4;overflow=hidden;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;" vertex="1" parent="t3">
          <mxGeometry y="182" width="270" height="22" as="geometry" />
        </mxCell>

        <!-- Reporting Views -->
        <mxCell id="v_grp" value="7 Standard Reporting Views (vw_*)" style="swimlane;fontStyle=1;align=center;fillColor=#F3E5F5;strokeColor=#8E24AA;" vertex="1" parent="1">
          <mxGeometry x="720" y="60" width="320" height="500" as="geometry" />
        </mxCell>
        <mxCell id="v1" value="vw_sentiment_summary&#xa;Total reviews, label counts, positive %" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#8E24AA;" vertex="1" parent="v_grp">
          <mxGeometry x="20" y="40" width="280" height="50" as="geometry" />
        </mxCell>
        <mxCell id="v2" value="vw_category_sentiment&#xa;Department × Class breakdown &amp; sentiment distribution" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#8E24AA;" vertex="1" parent="v_grp">
          <mxGeometry x="20" y="105" width="280" height="50" as="geometry" />
        </mxCell>
        <mxCell id="v3" value="vw_rating_vs_predicted&#xa;Ground-truth rating cross-tabulation matrix" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#8E24AA;" vertex="1" parent="v_grp">
          <mxGeometry x="20" y="170" width="280" height="50" as="geometry" />
        </mxCell>
        <mxCell id="v4" value="vw_low_confidence_reviews&#xa;Confidence &lt; 0.60 triage for human audit" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#8E24AA;" vertex="1" parent="v_grp">
          <mxGeometry x="20" y="235" width="280" height="50" as="geometry" />
        </mxCell>
        <mxCell id="v5" value="vw_department_kpis&#xa;Recommendation %, Negative Rate, Avg Rating" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#8E24AA;" vertex="1" parent="v_grp">
          <mxGeometry x="20" y="300" width="280" height="50" as="geometry" />
        </mxCell>
        <mxCell id="v6" value="vw_model_run_history&#xa;Version comparison, Macro-F1, promotion status" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#8E24AA;" vertex="1" parent="v_grp">
          <mxGeometry x="20" y="365" width="280" height="50" as="geometry" />
        </mxCell>
        <mxCell id="v7" value="vw_api_monitoring&#xa;Daily traffic volume, latency, average confidence" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#8E24AA;" vertex="1" parent="v_grp">
          <mxGeometry x="20" y="430" width="280" height="50" as="geometry" />
        </mxCell>

        <!-- Foreign Keys -->
        <mxCell id="fk1" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeWidth=2;strokeColor=#F57C00;" edge="1" parent="1" source="c3_2" target="c1_1" />
        <mxCell id="fk2" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeWidth=2;strokeColor=#F57C00;" edge="1" parent="1" source="c3_3" target="c2_1" />
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>"""

def build_drawio_api_service():
    return """<?xml version="1.0" encoding="UTF-8"?>
<mxfile host="app.diagrams.net" modified="2026-11-24T12:00:00.000Z" agent="Antigravity" version="22.0.0" type="device">
  <diagram id="api-arch" name="Flask REST API Service Architecture">
    <mxGraphModel dx="1200" dy="700" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1169" pageHeight="827" background="#ffffff" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
        
        <mxCell id="cl" value="Client Apps / Browsers&#xa;• Single-page UI&#xa;• Executive Dashboard&#xa;• External REST Clients" style="shape=actor;whiteSpace=wrap;html=1;fillColor=#E1F5FE;strokeColor=#0288D1;" vertex="1" parent="1">
          <mxGeometry x="50" y="160" width="130" height="150" as="geometry" />
        </mxCell>
        
        <mxCell id="fl" value="Flask REST API Server (src/api/app.py)&#xa;Port 5000 / Gunicorn WSGI" style="swimlane;fontStyle=1;align=center;fillColor=#FFF3E0;strokeColor=#EF6C00;" vertex="1" parent="1">
          <mxGeometry x="260" y="60" width="460" height="420" as="geometry" />
        </mxCell>
        
        <mxCell id="fl_mw" value="Middleware Layer&#xa;• Timing Middleware (sub-20ms p50 monitoring)&#xa;• ETH-02 Sanitized Structured Logger (No review text logged)&#xa;• X-Model-Version Response Header Injection" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#EF6C00;align=left;" vertex="1" parent="fl">
          <mxGeometry x="20" y="40" width="420" height="70" as="geometry" />
        </mxCell>
        
        <mxCell id="fl_sch" value="Input Validation (schemas.py)&#xa;• Max payload size 1 MB limit (HTTP 413)&#xa;• Empty / Whitespace detection (HTTP 422)&#xa;• Batch size cap 100 items (HTTP 422)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#EF6C00;align=left;" vertex="1" parent="fl">
          <mxGeometry x="20" y="130" width="420" height="70" as="geometry" />
        </mxCell>
        
        <mxCell id="fl_ep" value="Endpoint Routers&#xa;• POST /predict (Single inference)&#xa;• POST /predict/batch (Vectorized batch inference)&#xa;• GET /health &amp; GET /model/info (Operational state)&#xa;• GET /reviews &amp; GET /stats (Repository queries)&#xa;• GET /dashboard &amp; GET /dashboard/data (Analytics UI)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#EF6C00;align=left;" vertex="1" parent="fl">
          <mxGeometry x="20" y="220" width="420" height="95" as="geometry" />
        </mxCell>
        
        <mxCell id="fl_ms" value="ModelService Singleton (predict.py)&#xa;Loads active model.joblib once in-memory&#xa;Performs vectorized predict_proba() in ~24 ms" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFE0B2;strokeColor=#EF6C00;fontStyle=1;" vertex="1" parent="fl">
          <mxGeometry x="20" y="335" width="420" height="60" as="geometry" />
        </mxCell>
        
        <mxCell id="db" value="SQLite Persistence&#xa;(data/sentiment.db)&#xa;Asynchronous / Sync&#xa;insert_prediction(source='api')" style="shape=cylinder3;whiteSpace=wrap;html=1;fillColor=#E8F5E9;strokeColor=#2E7D32;" vertex="1" parent="1">
          <mxGeometry x="810" y="180" width="190" height="110" as="geometry" />
        </mxCell>

        <!-- Edges -->
        <mxCell id="e_c1" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeWidth=2;" edge="1" parent="1" source="cl" target="fl_mw" />
        <mxCell id="e_c2" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeWidth=2;" edge="1" parent="1" source="fl_mw" target="fl_sch" />
        <mxCell id="e_c3" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeWidth=2;" edge="1" parent="1" source="fl_sch" target="fl_ep" />
        <mxCell id="e_c4" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeWidth=2;" edge="1" parent="1" source="fl_ep" target="fl_ms" />
        <mxCell id="e_c5" style="edgeStyle=orthogonalEdgeStyle;html=1;strokeWidth=2;strokeColor=#2E7D32;" edge="1" parent="1" source="fl_ms" target="db" />
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>"""

# -------------------------------------------------------------
# 2. HIGH-RES PNG ARCHITECTURE DIAGRAM RENDERERS
# -------------------------------------------------------------

def render_system_architecture_png(out_path):
    fig, ax = plt.subplots(figsize=(14, 7), dpi=300)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 7)
    ax.axis("off")
    
    # Title
    fig.text(0.5, 0.95, "End-to-End System Architecture: Customer Sentiment Analysis",
             ha="center", va="center", fontsize=15, weight="bold", color="#1A237E")

    # Box 1: Data Ingestion
    r1 = patches.FancyBboxPatch((0.4, 0.8), 2.8, 5.3, boxstyle="round,pad=0.2",
                                facecolor="#E1F5FE", edgecolor="#0288D1", lw=2)
    ax.add_patch(r1)
    ax.text(1.8, 5.8, "1. Ingestion Layer", ha="center", weight="bold", fontsize=11, color="#01579B")
    
    sub1 = ("• Raw CSV (22,640 reviews)\n"
            "• Null & Duplicate Cleansing\n"
            "• Class Derivation (1-2/3/4-5)\n"
            "• Stratified 70/15/15 Split\n"
            "  - Train: 15,848 (70%)\n"
            "  - Val:   3,396 (15%)\n"
            "  - Test:  3,396 (15%)\n"
            "• Seed=42 Reproducibility")
    ax.text(0.6, 3.2, sub1, va="center", fontsize=8.5, linespacing=1.6)

    # Box 2: NLP & ML Pipeline
    r2 = patches.FancyBboxPatch((3.7, 0.8), 3.0, 5.3, boxstyle="round,pad=0.2",
                                facecolor="#EDE7F6", edgecolor="#512DA8", lw=2)
    ax.add_patch(r2)
    ax.text(5.2, 5.8, "2. NLP & ML Pipeline", ha="center", weight="bold", fontsize=11, color="#311B92")
    
    sub2 = ("• Custom TextPreprocessor:\n"
            "  - Lowercase, contraction fix\n"
            "  - Negation retention (didn't)\n"
            "  - WordNet Lemmatization\n"
            "• CountVectorizer (1-2 grams)\n"
            "• Hyperparameter Tuning (CV=5):\n"
            "  - MultinomialNB (Winner)\n"
            "  - Logistic Regression\n"
            "  - Random Forest & HistGB\n"
            "• Artifact: models/v1.1.0 (2.77MB)")
    ax.text(3.9, 3.2, sub2, va="center", fontsize=8.5, linespacing=1.6)

    # Box 3: SQLite Persistence Layer
    r3 = patches.FancyBboxPatch((7.2, 0.8), 2.9, 5.3, boxstyle="round,pad=0.2",
                                facecolor="#E8F5E9", edgecolor="#2E7D32", lw=2)
    ax.add_patch(r3)
    ax.text(8.65, 5.8, "3. SQLite Persistence", ha="center", weight="bold", fontsize=11, color="#1B5E20")
    
    sub3 = ("• SQLite (data/sentiment.db)\n"
            "• Tables:\n"
            "  - reviews (catalog)\n"
            "  - model_runs (registry)\n"
            "  - predictions (audit log)\n"
            "• 7 Analytical Views:\n"
            "  - vw_sentiment_summary\n"
            "  - vw_category_sentiment\n"
            "  - vw_department_kpis\n"
            "  - vw_api_monitoring\n"
            "• CSV Exports for BI refresh")
    ax.text(7.4, 3.2, sub3, va="center", fontsize=8.5, linespacing=1.6)

    # Box 4: Serving & Dashboards
    r4 = patches.FancyBboxPatch((10.6, 0.8), 3.0, 5.3, boxstyle="round,pad=0.2",
                                facecolor="#FFF3E0", edgecolor="#EF6C00", lw=2)
    ax.add_patch(r4)
    ax.text(12.1, 5.8, "4. Serving & Analytics", ha="center", weight="bold", fontsize=11, color="#E65100")
    
    sub4 = ("• Flask REST API (Port 5000):\n"
            "  - POST /predict (~24ms p50)\n"
            "  - POST /predict/batch (≤100)\n"
            "  - GET /health, GET /stats\n"
            "• Interactive Web UI (/)\n"
            "• Web Dashboard (/dashboard):\n"
            "  - Executive Overview\n"
            "  - Category Breakdown\n"
            "  - Model Telemetry\n"
            "• Power BI Desktop (.pbix)")
    ax.text(10.8, 3.2, sub4, va="center", fontsize=8.5, linespacing=1.6)

    # Arrows between boxes
    arrow_props = dict(arrowstyle="-|>", lw=2.5, color="#37474F", mutation_scale=18)
    ax.annotate("", xy=(3.6, 3.5), xytext=(3.3, 3.5), arrowprops=arrow_props)
    ax.annotate("", xy=(7.1, 3.5), xytext=(6.8, 3.5), arrowprops=arrow_props)
    ax.annotate("", xy=(10.5, 3.5), xytext=(10.2, 3.5), arrowprops=arrow_props)

    # Feedback / continuous improvement loop
    ax.annotate("", xy=(8.6, 0.7), xytext=(12.1, 0.7),
                arrowprops=dict(arrowstyle="-|>", lw=2, color="#78909C",
                                connectionstyle="arc3,rad=-0.15", mutation_scale=15))
    ax.text(10.35, 0.35, "Audit & Feedback Loop (Inference Logging)",
            ha="center", fontsize=8, style="italic", color="#455A64")

    plt.tight_layout()
    plt.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close()


def render_ml_pipeline_png(out_path):
    fig, ax = plt.subplots(figsize=(14, 6.5), dpi=300)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 6.5)
    ax.axis("off")

    fig.text(0.5, 0.94, "Machine Learning Training & Selection Pipeline",
             ha="center", va="center", fontsize=14, weight="bold", color="#1A237E")

    steps = [
        ("Raw Text Ingestion", "22,640 Women's Apparel reviews\nRating 1-2: Negative (11.8%)\nRating 3: Neutral (10.9%)\nRating 4-5: Positive (77.3%)", "#E1F5FE", "#0288D1"),
        ("Stratified Split", "Fixed Random Seed: 42\nTrain: 15,848 (70%)\nVal:   3,396 (15%)\nTest:  3,396 (15%)", "#E8F5E9", "#388E3C"),
        ("NLP Preprocessing", "TextPreprocessor (sklearn mixin)\n• Contraction expansion\n• Negation retention (didn't)\n• WordNet Lemmatization", "#FFF3E0", "#F57C00"),
        ("Feature Vectorizer", "CountVectorizer (1-2 ngrams)\nvs. TfidfVectorizer (sublinear)\nVocab: ~15,000 terms\nClass imbalance weighting", "#EDE7F6", "#7B1FA2"),
        ("Candidate Tuning", "Stratified 5-Fold CV:\n• MNB (BoW): Val F1 0.6595\n• LogReg (TFIDF): Val F1 0.6437\n• RF (TFIDF): Val F1 0.6020\n• HistGB (SVD): Val F1 0.5345", "#FCE4EC", "#C2185B"),
        ("Active Model & Deploy", "Winner: Tuned MultinomialNB\nTest Macro-F1: 0.6602\nTest Accuracy: 82.89%\nArtifact: model.joblib (2.77MB)", "#FFF9C4", "#FBC02D")
    ]

    x_positions = [0.4, 2.7, 5.0, 7.3, 9.6, 11.9]
    for i, (title, desc, bg, border) in enumerate(steps):
        x = x_positions[i]
        box = patches.FancyBboxPatch((x, 1.2), 1.9, 4.3, boxstyle="round,pad=0.15",
                                     facecolor=bg, edgecolor=border, lw=1.8)
        ax.add_patch(box)
        ax.text(x + 0.95, 5.15, f"Step {i+1}", ha="center", weight="bold", fontsize=9, color=border)
        ax.text(x + 0.95, 4.75, title, ha="center", weight="bold", fontsize=8.5, color="#212121")
        ax.text(x + 0.95, 2.8, desc, ha="center", va="center", fontsize=7.2, linespacing=1.4)
        
        if i < len(steps) - 1:
            ax.annotate("", xy=(x_positions[i+1], 3.35), xytext=(x + 1.9, 3.35),
                        arrowprops=dict(arrowstyle="-|>", lw=2, color="#455A64", mutation_scale=14))

    plt.tight_layout()
    plt.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close()


def render_database_er_png(out_path):
    fig, ax = plt.subplots(figsize=(13, 6.5), dpi=300)
    ax.set_xlim(0, 13)
    ax.set_ylim(0, 6.5)
    ax.axis("off")

    fig.text(0.5, 0.94, "Relational Database Schema (ANSI SQLite) & Analytical Views",
             ha="center", va="center", fontsize=14, weight="bold", color="#1B5E20")

    # Table 1: reviews
    r1 = patches.FancyBboxPatch((0.5, 1.0), 3.5, 4.8, boxstyle="round,pad=0.15",
                                facecolor="#E3F2FD", edgecolor="#1976D2", lw=2)
    ax.add_patch(r1)
    ax.text(2.25, 5.5, "TABLE: reviews (22,640)", ha="center", weight="bold", fontsize=10.5, color="#0D47A1")
    t1_text = (
        "PK  id : INTEGER\n"
        "    clothing_id : INTEGER\n"
        "    age : INTEGER\n"
        "    title : TEXT\n"
        "    review_text : TEXT NOT NULL\n"
        "    rating : INTEGER (CHECK 1..5)\n"
        "    sentiment_label : TEXT (neg/neu/pos)\n"
        "    recommended_ind : INTEGER (0/1)\n"
        "    positive_feedback_count : INTEGER\n"
        "    division_name : TEXT\n"
        "    department_name : TEXT\n"
        "    class_name : TEXT\n"
        "    created_at : TIMESTAMP"
    )
    ax.text(0.7, 3.2, t1_text, va="center", fontsize=7.8, linespacing=1.45, fontfamily="monospace")

    # Table 2: model_runs
    r2 = patches.FancyBboxPatch((4.7, 3.4), 3.8, 2.4, boxstyle="round,pad=0.15",
                                facecolor="#E8F5E9", edgecolor="#388E3C", lw=2)
    ax.add_patch(r2)
    ax.text(6.6, 5.5, "TABLE: model_runs (Registry)", ha="center", weight="bold", fontsize=10.5, color="#1B5E20")
    t2_text = (
        "PK  model_version : TEXT (e.g. v1.1.0)\n"
        "    algorithm : TEXT NOT NULL\n"
        "    parameters_json : TEXT\n"
        "    metrics_json : TEXT\n"
        "    trained_at : TIMESTAMP\n"
        "    is_active : BOOLEAN"
    )
    ax.text(4.9, 4.3, t2_text, va="center", fontsize=7.8, linespacing=1.45, fontfamily="monospace")

    # Table 3: predictions
    r3 = patches.FancyBboxPatch((4.7, 0.7), 3.8, 2.4, boxstyle="round,pad=0.15",
                                facecolor="#FFF3E0", edgecolor="#F57C00", lw=2)
    ax.add_patch(r3)
    ax.text(6.6, 2.8, "TABLE: predictions (Inferences)", ha="center", weight="bold", fontsize=10.5, color="#E65100")
    t3_text = (
        "PK  id : INTEGER\n"
        "FK  review_id : INTEGER -> reviews.id\n"
        "FK  model_version : TEXT -> model_runs\n"
        "    predicted_label : TEXT\n"
        "    confidence : REAL (0.0 .. 1.0)\n"
        "    prob_negative / neutral / positive\n"
        "    source : TEXT (api / batch)"
    )
    ax.text(4.9, 1.6, t3_text, va="center", fontsize=7.8, linespacing=1.45, fontfamily="monospace")

    # Views box
    r4 = patches.FancyBboxPatch((9.2, 0.7), 3.3, 5.1, boxstyle="round,pad=0.15",
                                facecolor="#F3E5F5", edgecolor="#8E24AA", lw=2)
    ax.add_patch(r4)
    ax.text(10.85, 5.5, "7 Reporting Views (vw_*)", ha="center", weight="bold", fontsize=10.5, color="#4A148C")
    views_text = (
        "1. vw_sentiment_summary:\n"
        "   Total counts, class split\n\n"
        "2. vw_category_sentiment:\n"
        "   Department x Class metrics\n\n"
        "3. vw_rating_vs_predicted:\n"
        "   Confusion matrix proxy\n\n"
        "4. vw_low_confidence_reviews:\n"
        "   Confidence < 0.60 triage\n\n"
        "5. vw_department_kpis:\n"
        "   Recommendation & Negative rate\n\n"
        "6. vw_model_run_history:\n"
        "   F1 comparison & telemetry\n\n"
        "7. vw_api_monitoring:\n"
        "   Traffic volume, p50/p95 latency"
    )
    ax.text(9.4, 3.0, views_text, va="center", fontsize=7.8, linespacing=1.2)

    # Relationships
    ax.annotate("", xy=(4.6, 2.0), xytext=(4.1, 2.0),
                arrowprops=dict(arrowstyle="-|>", lw=2, color="#F57C00", mutation_scale=14))
    ax.annotate("", xy=(6.6, 3.3), xytext=(6.6, 3.1),
                arrowprops=dict(arrowstyle="-|>", lw=2, color="#388E3C", mutation_scale=14))
    ax.annotate("", xy=(9.1, 3.2), xytext=(8.6, 2.0),
                arrowprops=dict(arrowstyle="-|>", lw=2, color="#8E24AA", mutation_scale=14))

    plt.tight_layout()
    plt.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close()


def render_api_service_png(out_path):
    fig, ax = plt.subplots(figsize=(13, 6), dpi=300)
    ax.set_xlim(0, 13)
    ax.set_ylim(0, 6)
    ax.axis("off")

    fig.text(0.5, 0.94, "Flask Production REST API & Latency Architecture",
             ha="center", va="center", fontsize=14, weight="bold", color="#B71C1C")

    # Client
    c_box = patches.FancyBboxPatch((0.4, 1.5), 2.2, 3.4, boxstyle="round,pad=0.15",
                                   facecolor="#E1F5FE", edgecolor="#0288D1", lw=2)
    ax.add_patch(c_box)
    ax.text(1.5, 4.5, "HTTP Clients", ha="center", weight="bold", fontsize=10.5, color="#01579B")
    c_text = "• Web Browser UI (/)\n• Dashboard (/dashboard)\n• cURL / Python requests\n• External Microservices"
    ax.text(0.6, 3.0, c_text, va="center", fontsize=8.2, linespacing=1.6)

    # Flask App Box
    f_box = patches.FancyBboxPatch((3.4, 0.6), 5.8, 4.8, boxstyle="round,pad=0.15",
                                   facecolor="#FFF3E0", edgecolor="#E65100", lw=2)
    ax.add_patch(f_box)
    ax.text(6.3, 5.1, "Flask Application (src/api/app.py) : Port 5000",
            ha="center", weight="bold", fontsize=11, color="#BF360C")

    # Inside Flask
    sub_layers = [
        ("Timing & Logging Middleware", "Request duration profiler; ETH-02 structured log (no review text); X-Model-Version header", 4.0),
        ("Validation Layer (schemas.py)", "1MB payload cap (413); Non-empty text check (422); Batch size ≤ 100", 2.8),
        ("ModelService Singleton", "Loads model.joblib into memory; Fast vectorized predict_proba(); Latency ~24ms p50", 1.6)
    ]
    for title, desc, y in sub_layers:
        sb = patches.FancyBboxPatch((3.7, y - 0.45), 5.2, 0.9, boxstyle="round,pad=0.1",
                                    facecolor="#FFFFFF", edgecolor="#EF6C00", lw=1.2)
        ax.add_patch(sb)
        ax.text(3.9, y + 0.22, title, weight="bold", fontsize=8.5, color="#E65100")
        ax.text(3.9, y - 0.15, desc, fontsize=7.2, color="#424242")

    # Database Box
    d_box = patches.FancyBboxPatch((10.0, 1.5), 2.5, 3.4, boxstyle="round,pad=0.15",
                                   facecolor="#E8F5E9", edgecolor="#2E7D32", lw=2)
    ax.add_patch(d_box)
    ax.text(11.25, 4.5, "SQLite Engine", ha="center", weight="bold", fontsize=10.5, color="#1B5E20")
    d_text = "• Connection pooling\n• Automatic schema init\n• Inferences persisted\n  (source='api')\n• Fast view reads"
    ax.text(10.2, 3.0, d_text, va="center", fontsize=8.2, linespacing=1.6)

    # Connecting arrows
    ax.annotate("", xy=(3.3, 3.2), xytext=(2.7, 3.2),
                arrowprops=dict(arrowstyle="<|-|>", lw=2, color="#37474F", mutation_scale=15))
    ax.annotate("", xy=(9.9, 2.0), xytext=(9.3, 2.0),
                arrowprops=dict(arrowstyle="-|>", lw=2, color="#2E7D32", mutation_scale=15))

    plt.tight_layout()
    plt.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close()


def main():
    print("Writing .drawio files...")
    drawio_files = {
        "system_architecture.drawio": build_drawio_system_architecture(),
        "ml_pipeline_architecture.drawio": build_drawio_ml_pipeline(),
        "database_er_architecture.drawio": build_drawio_database_er(),
        "api_service_architecture.drawio": build_drawio_api_service(),
    }
    for fname, content in drawio_files.items():
        (DOCS_DIR / fname).write_text(content, encoding="utf-8")
        (CHAPTERS_DIR / fname).write_text(content, encoding="utf-8")
        print(f"Saved {fname} to docs and Chapters")

    print("Rendering high-res PNG architecture diagrams...")
    render_system_architecture_png(CHAPTERS_DIR / "system_architecture.png")
    render_system_architecture_png(DOCS_DIR / "system_architecture.png")
    
    render_ml_pipeline_png(CHAPTERS_DIR / "ml_pipeline_architecture.png")
    render_ml_pipeline_png(DOCS_DIR / "ml_pipeline_architecture.png")
    
    render_database_er_png(CHAPTERS_DIR / "database_er_architecture.png")
    render_database_er_png(DOCS_DIR / "database_er_architecture.png")
    
    render_api_service_png(CHAPTERS_DIR / "api_service_architecture.png")
    render_api_service_png(DOCS_DIR / "api_service_architecture.png")
    
    print("All draw.io and PNG diagrams successfully generated!")

if __name__ == "__main__":
    main()
