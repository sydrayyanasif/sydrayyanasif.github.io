"""Build the public CV with reportlab==4.4.3."""
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable

ROOT = Path(__file__).resolve().parents[1]
INK = colors.HexColor('#1b2937')
TEAL = colors.HexColor('#006455')
MUTED = colors.HexColor('#455c6c')
body = ParagraphStyle('body', fontName='Helvetica', fontSize=10, leading=14,
                      textColor=INK, spaceAfter=5)
heading = ParagraphStyle('heading', parent=body, fontName='Helvetica-Bold',
                         fontSize=11, textColor=TEAL, spaceBefore=10, spaceAfter=3)
title = ParagraphStyle('title', parent=body, fontName='Helvetica-Bold',
                       fontSize=25, leading=29, textColor=INK, spaceAfter=3)
sub = ParagraphStyle('sub', parent=body, fontName='Helvetica-Bold',
                     fontSize=10.5, spaceBefore=4, spaceAfter=2)
story = []

def p(text, style=body):
    story.append(Paragraph(text, style))

def section(label):
    p(label.upper(), heading)
    story.append(HRFlowable(width='100%', thickness=0.6,
                            color=colors.HexColor('#aecbc3'), spaceAfter=4))

def link(url, label):
    return f'<a href="{url}" color="#006455">{label}</a>'

github = 'https://github.com/sydrayyanasif'
site = 'https://sydrayyanasif.github.io'
p('Syed Rayyan Ali', title)
p('Associate Software Engineer | India &nbsp;·&nbsp; ' +
  link(site + '/', 'Portfolio') + ' &nbsp;·&nbsp; ' + link(github, 'GitHub') +
  ' &nbsp;·&nbsp; ' + link('https://www.linkedin.com/in/syed-rayyan-ali-a36387226/', 'LinkedIn'))
p('I build Python applications for document retrieval and AI-assisted software development. '
  'My projects explore data pipelines, retrieval and machine learning evaluation.')
section('Education')
p('Master of Computer Applications · Aligarh Muslim University · 2024–2026', sub)
p('First Division with Distinction · 8.042/10')
p('BSc (Honours) in Physics · Aligarh Muslim University · 2021–2023', sub)
p('First Division · 7.271/10')
section('Experience')
p('Associate Software Engineer · Accenture · Jul 2026–Present', sub)
p('Contribute to an AI-assisted software development framework with human review. Built a '
  'document assistant using Python and LangChain, from parsing and embeddings to vector retrieval. '
  'Wrote tests and evaluated generated answers.')
p('Analyst, AI/LLM Practice · Innodata · Jan–Jun 2026', sub)
p('Evaluated answers for accuracy and safety, developed a Python tool for training data, '
  'and reviewed model-generated code.')
p('Python Intern · Upskill Campus · Dec 2025–Jan 2026', sub)
p('Automated data collection and built a job listing scraper with CSV export.')
section('Selected projects')
p(link(site + '/streaming-ml-platform/benchmark.html', 'Streaming ML Platform'), sub)
p('On 46,543 scored NYC taxi trips, updating every 250 trips yielded $1.71 mean absolute '
  'fare error versus $2.04 when updating every 4,000.')
p(link(github + '/LocalMind', 'LocalMind'), sub)
p('Built a document research workspace with hybrid retrieval, source citations and a local '
  'SQLite library. On 12 paraphrased questions, hybrid search found 11 expected passages '
  'in the top three versus two for keyword search.')
p(link(github + '/parallel-doc-intelligence', 'Parallel Document Intelligence'), sub)
p('Compared serial, threaded, process and hybrid document processing with ordered output '
  'parity checks and recorded benchmark runs.')
p(link(site + '/llm-evaluation-lab/benchmark.html', 'LLM Evaluation Lab'), sub)
p('Evaluated HaluEval answer support and used a length-only control to investigate a '
  'shortcut in the original benchmark.')
section('Technical skills')
p('Python, SQL, Java, JavaScript, scikit-learn, PyTorch, TensorFlow, LangChain, FAISS, '
  'pandas, MLflow, Streamlit, React, Node.js, MongoDB, Docker, GitHub Actions')

if __name__ == '__main__':
    doc = SimpleDocTemplate(str(ROOT / 'Syed-Rayyan-Ali-CV.pdf'), pagesize=A4,
                            leftMargin=17*mm, rightMargin=17*mm,
                            topMargin=12*mm, bottomMargin=12*mm,
                            title='Syed Rayyan Ali — CV', author='Syed Rayyan Ali')
    doc.build(story)
