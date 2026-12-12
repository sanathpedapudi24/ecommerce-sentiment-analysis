from pathlib import Path

# 1. Fix Cloud Architecting.tex
p = Path(r"C:\Users\cherr\Downloads\ecommerce-sentiment-analysis\AI&DS Internship Report Template\Chapters\Cloud Architecting.tex")
txt = p.read_text(encoding="utf-8")

# Fix all figure widths to fit inside \textwidth (14.7cm)
for old_w, new_w in [
    ("width=15.5cm", r"width=\textwidth"),
    ("width=14cm", r"width=0.96\textwidth"),
    ("width=13cm", r"width=0.92\textwidth"),
    ("width=11.5cm", r"width=0.82\textwidth"),
    ("width=10.5cm", r"width=0.76\textwidth"),
    ("width=10cm", r"width=0.72\textwidth"),
    ("width=9.5cm", r"width=0.68\textwidth"),
]:
    txt = txt.replace(old_w, new_w)

# Fix section titles that slightly overflowed
txt = txt.replace(
    r"\section{\textbf{Foundations of Sentiment Analysis in E-Commerce}}",
    r"\section{\textbf{Sentiment Analysis in E-Commerce}}",
)
txt = txt.replace(
    r"\section{\textbf{Model Performance Benchmarking and Evaluation}}",
    r"\section{\textbf{Model Benchmarking and Evaluation}}",
)
txt = txt.replace(
    r"\section{\textbf{Acceptance Gates, Fairness Audit, and Complaint Themes}}",
    r"\section{\textbf{Acceptance Gates and Fairness Audit}}",
)

# Wrap Table 4.1 in resizebox{\textwidth}{!}
old_tab = (
    "\\begin{tabular}{llccc}\n"
    "\\toprule\n"
    "\\textbf{Model} & \\textbf{Configuration / Features} & \\textbf{Val Acc} & \\textbf{Val Macro-F1} & \\textbf{Weighted-F1} \\\\"
)
new_tab = (
    "\\resizebox{\\textwidth}{!}{%\n"
    "\\begin{tabular}{llccc}\n"
    "\\toprule\n"
    "\\textbf{Model} & \\textbf{Configuration / Features} & \\textbf{Val Acc} & \\textbf{Val Macro-F1} & \\textbf{Weighted-F1} \\\\"
)
assert old_tab in txt, "old_tab not found"
txt = txt.replace(old_tab, new_tab)

old_tab_end = (
    "Tuned HistGradientBoosting & TF-IDF $\\rightarrow$ SVD (50), lr=0.1 & 0.8071 & 0.5345 & 0.7764 \\\\\n"
    "\\bottomrule\n"
    "\\end{tabular}"
)
new_tab_end = (
    "Tuned HistGradientBoosting & TF-IDF $\\rightarrow$ SVD (50), lr=0.1 & 0.8071 & 0.5345 & 0.7764 \\\\\n"
    "\\bottomrule\n"
    "\\end{tabular}%\n"
    "}"
)
assert old_tab_end in txt, "old_tab_end not found"
txt = txt.replace(old_tab_end, new_tab_end)

# Add short LOF/LOT titles for long captions so LOF/LOT never overflow
caption_shorts = [
    (
        r"\caption{End-to-End System Architecture (editable source: \texttt{docs/architecture.tldr})}",
        r"\caption[End-to-End System Architecture]{End-to-End System Architecture (editable source: \texttt{docs/architecture.tldr})}",
    ),
    (
        r"\caption{NLP \& Machine Learning Training Pipeline (editable source: \texttt{docs/ml\_pipeline.tldr})}",
        r"\caption[NLP \& Machine Learning Training Pipeline]{NLP \& Machine Learning Training Pipeline (editable source: \texttt{docs/ml\_pipeline.tldr})}",
    ),
    (
        r"\caption{Relational Database Schema \& Reporting Views (editable source: \texttt{docs/database\_schema.tldr})}",
        r"\caption[Relational Database Schema \& Reporting Views]{Relational Database Schema \& Reporting Views (editable source: \texttt{docs/database\_schema.tldr})}",
    ),
    (
        r"\caption{Flask REST API \& Serving Architecture (editable source: \texttt{docs/api\_architecture.tldr})}",
        r"\caption[Flask REST API \& Serving Architecture]{Flask REST API \& Serving Architecture (editable source: \texttt{docs/api\_architecture.tldr})}",
    ),
    (
        r"\caption{Live Demo: Interactive Review Sentiment Web Interface (\texttt{http://localhost:5000/})}",
        r"\caption[Live Demo: Interactive Review Sentiment Web Interface]{Live Demo: Interactive Review Sentiment Web Interface (\texttt{http://localhost:5000/})}",
    ),
    (
        r"\caption{Candidate Model Comparison on Validation Set (\texttt{reports/evaluation.md} §2)}",
        r"\caption[Candidate Model Comparison on Validation Set]{Candidate Model Comparison on Validation Set (\texttt{reports/evaluation.md} §2)}",
    ),
    (
        r"\caption{Subgroup Fairness Audit across Departments and Age Bands (\texttt{reports/evaluation.md} §5)}",
        r"\caption[Subgroup Fairness Audit across Departments and Age Bands]{Subgroup Fairness Audit across Departments and Age Bands (\texttt{reports/evaluation.md} §5)}",
    ),
]
for old_c, new_c in caption_shorts:
    txt = txt.replace(old_c, new_c)

# Allow clean line breaks in long \texttt{vw_...} list
txt = txt.replace(
    r"(\texttt{vw\_sentiment\_summary}, \texttt{vw\_sentiment\_by\_department}, \texttt{vw\_department\_kpis}, \texttt{vw\_rating\_vs\_predicted}, \texttt{vw\_low\_confidence\_reviews}, \texttt{vw\_model\_run\_history}, and \texttt{vw\_api\_monitoring})",
    r"(\texttt{vw\_sentiment\_summary}, \texttt{vw\_sentiment\_by\_department}, \texttt{vw\_department\_kpis}, \texttt{vw\_rating\_vs\_predicted}, \texttt{vw\_low\_confidence\_reviews}, \texttt{vw\_model\_run\_history}, and \texttt{vw\_api\_monitoring})",
)

p.write_text(txt, encoding="utf-8")
print("Updated Cloud Architecting.tex!")

# 2. Fix Appendix A table width in references.tex
r = Path(r"C:\Users\cherr\Downloads\ecommerce-sentiment-analysis\AI&DS Internship Report Template\Chapters\references.tex")
rtxt = r.read_text(encoding="utf-8")
rtxt = rtxt.replace(
    r"\begin{tabular}{lp{3.5cm}p{7.5cm}}",
    "\\resizebox{\\textwidth}{!}{%\n\\begin{tabular}{llp{8.5cm}}",
)
rtxt = rtxt.replace(
    "\\end{tabular}\n\\caption{Production REST API Specification}",
    "\\end{tabular}%\n}\n\\caption{Production REST API Specification}",
)
r.write_text(rtxt, encoding="utf-8")
print("Updated references.tex!")

# 3. Fix cloudfoundations.tex Chapter 1 figure widths
c1 = Path(r"C:\Users\cherr\Downloads\ecommerce-sentiment-analysis\AI&DS Internship Report Template\Chapters\cloudfoundations.tex")
c1txt = c1.read_text(encoding="utf-8")
c1txt = c1txt.replace("width=11.5cm", r"width=0.82\textwidth")
c1txt = c1txt.replace("width=11cm", r"width=0.78\textwidth")
c1txt = c1txt.replace("width=10.5cm", r"width=0.75\textwidth")
c1txt = c1txt.replace("width=9.5cm", r"width=0.68\textwidth")
c1.write_text(c1txt, encoding="utf-8")
print("Updated cloudfoundations.tex!")
