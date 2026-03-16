#!/usr/bin/env python3
"""
Generate LaTeX documentation for BlueAnt data sources
Reads metadata from R and creates individual LaTeX files
"""

import subprocess
import json
import os
import re
from pathlib import Path

OUTPUT_DIR = Path("data_models")
OUTPUT_DIR.mkdir(exist_ok=True)

# LaTeX template
LATEX_TEMPLATE = r"""
\documentclass[11pt,a4paper]{{article}}
\usepackage[utf8]{{inputenc}}
\usepackage[margin=2.5cm]{{geometry}}
\usepackage{{hyperref}}
\usepackage{{xcolor}}
\usepackage{{enumitem}}

\title{{\textbf{{Data Model Documentation}} \\ {title}}}
\author{{BlueAnt Data Source}}
\date{{Documented: March 12, 2026}}

\begin{{document}}

\maketitle

\section*{{Dataset Identification}}
\begin{{itemize}}[leftmargin=*]
    \item \textbf{{Dataset ID:}} {dataset_id}
    \item \textbf{{BlueAnt Category:}} {category}
\end{{itemize}}

\section{{Metadata}}
\begin{{itemize}}[leftmargin=*]
    \item \textbf{{Title:}} {title}
    \item \textbf{{License:}} {license}
    \item \textbf{{Authentication:}} {auth}
\end{{itemize}}

\section{{Description}}
{description}

\section{{Data Access}}
\begin{{itemize}}[leftmargin=*]
    \item \textbf{{Source URL:}} \href{{{source_url}}}{{{source_url_display}}}
    \item \textbf{{Documentation URL:}} \href{{{doc_url}}}{{{doc_url_display}}}
    \item \textbf{{Download Method:}} BlueAnt R package
\end{{itemize}}

\section{{Citation}}
{citation}

\section{{Notes}}
\begin{{itemize}}[leftmargin=*]
    \item \textbf{{Postprocessing Required:}} {postprocess}
    \item This is a metadata-only documentation. Download data via BlueAnt to inspect full structure.
\end{{itemize}}

\end{{document}}
""".strip()

def escape_latex(text):
    """Escape special LaTeX characters"""
    if text == "N/A" or text is None:
        return "N/A"
    text = str(text)
    replacements = {
        '&': r'\&',
        '%': r'\%',
        '$': r'\$',
        '#': r'\#',
        '_': r'\_',
        '{': r'\{',
        '}': r'\}',
        '~': r'\textasciitilde{}',
        '^': r'\^{}',
        '\\': r'\textbackslash{}'
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    return text

def get_blueant_sources():
    """Extract source metadata from BlueAnt"""
    r_script = """
    library(blueant)
    options(warn=-1)
    
    categories <- c('biological', 'seaice', 'sst', 'ocean_color', 'topography',
                    'oceanographic', 'altimetry', 'meteorological', 'reanalysis', 'sdm')
    
    result <- list()
    for (cat in categories) {
        func <- get(paste0('sources_', cat))
        sources_df <- func()
        for (i in 1:nrow(sources_df)) {
            item <- list(
                category = toupper(cat),
                name = sources_df$name[i],
                description = if(!is.null(sources_df$description[i])) sources_df$description[i] else 'N/A',
                source_url = if(!is.null(sources_df$source_url[i])) sources_df$source_url[i] else 'N/A',
                doc_url = if(!is.null(sources_df$doc_url[i])) sources_df$doc_url[i] else 'N/A',
                citation = if(!is.null(sources_df$citation[i])) sources_df$citation[i] else 'N/A',
                license = if(!is.null(sources_df$license[i])) sources_df$license[i] else 'N/A',
                authentication_note = if(!is.null(sources_df$authentication_note[i])) sources_df$authentication_note[i] else 'None'
            )
            result[[length(result)+1]] <- item
        }
    }
    cat(jsonlite::toJSON(result, auto_unbox=TRUE))
    """
    
    try:
        result = subprocess.run(['Rscript', '-e', r_script], 
                              capture_output=True, text=True, timeout=120)
        if result.returncode == 0:
            return json.loads(result.stdout)
        else:
            print(f"R script error: {result.stderr}")
            return []
    except Exception as e:
        print(f"Error running R: {e}")
        return []

def sanitize_filename(name):
    """Create safe filename from source name"""
    # Remove special characters, keep alphanumeric and spaces
    name = re.sub(r'[^\w\s-]', '', name)
    # Replace spaces with underscores
    name = re.sub(r'[\s]+', '_', name)
    # Limit length
    return name[:100]

def generate_latex(source_meta):
    """Generate LaTeX document for a source"""
    dataset_id = sanitize_filename(source_meta['name'])
    
    # Handle URLs (might be lists or strings)
    source_url = source_meta.get('source_url', 'N/A')
    if isinstance(source_url, list):
        source_url = source_url[0] if source_url else 'N/A'
    source_url = str(source_url)
    
    doc_url = source_meta.get('doc_url', 'N/A')
    if isinstance(doc_url, list):
        doc_url = doc_url[0] if doc_url else 'N/A'
    doc_url = str(doc_url)
    
    # Prepare template variables
    vars = {
        'dataset_id': escape_latex(dataset_id),
        'category': escape_latex(source_meta['category']),
        'title': escape_latex(source_meta['name']),
        'license': escape_latex(source_meta.get('license', 'N/A')),
        'auth': escape_latex(source_meta.get('authentication_note', 'None')),
        'description': escape_latex(source_meta.get('description', 'N/A')),
        'source_url': source_url,
        'source_url_display': escape_latex(source_url[:60] + '...'),
        'doc_url': doc_url,
        'doc_url_display': escape_latex(doc_url[:60] + '...'),
        'citation': escape_latex(source_meta.get('citation', 'N/A')),
        'postprocess': 'Yes' if source_meta.get('postprocess') else 'No'
    }
    
    return LATEX_TEMPLATE.format(**vars)

def main():
    print("Extracting metadata from BlueAnt...")
    sources = get_blueant_sources()
    
    if not sources:
        print("No sources found or error occurred")
        return
    
    print(f"Found {len(sources)} sources")
    print(f"Generating LaTeX files in {OUTPUT_DIR}/...")
    
    for i, source in enumerate(sources, 1):
        # Skip SO-CPR as already done
        if 'Southern Ocean Continuous Plankton Recorder' in source['name']:
            print(f"[{i}/{len(sources)}] Skipping {source['name']} (already documented)")
            continue
        
        filename = sanitize_filename(source['name']) + '.tex'
        filepath = OUTPUT_DIR / filename
        
        latex_content = generate_latex(source)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(latex_content)
        
        print(f"[{i}/{len(sources)}] Created {filename}")
    
    print(f"\nDone! LaTeX files saved to {OUTPUT_DIR}/")
    print("You can compile them with: pdflatex <filename>.tex")

if __name__ == '__main__':
    main()
