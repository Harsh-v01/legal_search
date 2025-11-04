import os
import re
import webbrowser
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class SimpleSearchEngine:
    def __init__(self):
        self.documents = {}
        self.vectorizer = None
        self.tfidf_matrix = None
        self.doc_names = []
        self.load_documents()
        self.setup_search()
    
    def load_documents(self):
        for filename in os.listdir("documents"):
            if filename.endswith('.txt'):
                with open(os.path.join("documents", filename), "r", encoding="utf-8") as f:
                    content = f.read().strip()
                    if content:
                        self.documents[filename] = content
    
    def clean_text(self, text):
        text = re.sub(r'\s+', ' ', text)
        text = re.sub(r'[^\w\s\-\.]', ' ', text)
        return text.strip()
    
    def setup_search(self):
        if not self.documents:
            return
        self.doc_names = list(self.documents.keys())
        cleaned_docs = [self.clean_text(doc) for doc in self.documents.values()]
        self.vectorizer = TfidfVectorizer(max_features=1000, stop_words='english', ngram_range=(1, 2))
        self.tfidf_matrix = self.vectorizer.fit_transform(cleaned_docs)
    
    def search(self, query, max_results=5):
        if not self.vectorizer or not query.strip():
            return []
        clean_query = self.clean_text(query)
        query_vector = self.vectorizer.transform([clean_query])
        similarities = cosine_similarity(query_vector, self.tfidf_matrix).flatten()
        results = []
        for i, score in enumerate(similarities):
            if score > 0:
                results.append({
                    'filename': self.doc_names[i],
                    'content': self.documents[self.doc_names[i]],
                    'score': round(score, 3)
                })
        results.sort(key=lambda x: x['score'], reverse=True)
        return results[:max_results]

search_engine = SimpleSearchEngine()

def create_html_interface():
    sample_docs = list(search_engine.documents.items())[:10]
    html = f"""<!DOCTYPE html>
<html>
<head>
    <title>Legal Document Search</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            max-width: 900px;
            margin: 50px auto;
            padding: 20px;
            background-color: #f9f9f9;
        }}
        
        .header {{
            text-align: center;
            margin-bottom: 40px;
        }}
        
        h1 {{
            color: #333;
            margin-bottom: 10px;
        }}
        
        .subtitle {{
            color: #666;
            font-size: 16px;
        }}
        
        .search-box {{
            width: 100%;
            padding: 15px;
            font-size: 16px;
            border: 2px solid #ddd;
            border-radius: 8px;
            margin-bottom: 30px;
            box-sizing: border-box;
        }}
        
        .search-box:focus {{
            border-color: #4CAF50;
            outline: none;
        }}
        
        .results {{
            margin-top: 20px;
        }}
        
        .result {{
            background: white;
            border: 1px solid #ddd;
            border-radius: 8px;
            padding: 20px;
            margin-bottom: 15px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        
        .doc-name {{
            font-weight: bold;
            color: #2c5aa0;
            margin-bottom: 10px;
            font-size: 18px;
        }}
        
        .doc-content {{
            line-height: 1.6;
            color: #444;
            margin-bottom: 10px;
        }}
        
        .score {{
            color: #666;
            font-size: 14px;
        }}
        
        .highlight {{
            background-color: #ffeb3b;
            padding: 2px 4px;
            border-radius: 3px;
        }}
        
        .no-results {{
            text-align: center;
            color: #666;
            font-style: italic;
            padding: 40px;
            background: white;
            border-radius: 8px;
            border: 1px solid #ddd;
        }}
        
        .example-searches {{
            background: white;
            padding: 15px;
            border-radius: 8px;
            border: 1px solid #ddd;
            margin-bottom: 20px;
        }}
        
        .example-search {{
            display: inline-block;
            background: #e3f2fd;
            color: #1976d2;
            padding: 5px 10px;
            margin: 3px;
            border-radius: 15px;
            cursor: pointer;
            font-size: 14px;
        }}
        
        .example-search:hover {{
            background: #bbdefb;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>📚 Legal Document Search</h1>
        <p class="subtitle">Search through {len(search_engine.documents)} legal documents</p>
    </div>
    
    <input type="text" class="search-box" id="searchInput" 
           placeholder="Enter search terms... (e.g., Supreme Court, Section 420, murder case)">
    
    <div class="example-searches">
        <span class="example-search" onclick="searchFor('Supreme Court')">Supreme Court</span>
        <span class="example-search" onclick="searchFor('Section 420')">Section 420</span>
        <span class="example-search" onclick="searchFor('murder')">murder</span>
        <span class="example-search" onclick="searchFor('consumer protection')">consumer protection</span>
    </div>
    
    <div class="results" id="results">
        <div class="no-results">
            Enter a search term above to find relevant legal documents
        </div>
    </div>

    <script>
        const documents = {dict(sample_docs)};
        
        function searchFor(term) {{
            document.getElementById('searchInput').value = term;
            performSearch(term);
        }}
        
        function performSearch(query) {{
            const resultsDiv = document.getElementById('results');
            
            if (!query.trim()) {{
                resultsDiv.innerHTML = '<div class="no-results">Enter a search term above to find relevant legal documents</div>';
                return;
            }}
            
            const results = [];
            const searchTerm = query.toLowerCase();
            
            for (const [filename, content] of Object.entries(documents)) {{
                const contentLower = content.toLowerCase();
                if (contentLower.includes(searchTerm)) {{
                    const matches = (contentLower.match(new RegExp(searchTerm, 'g')) || []).length;
                    const firstMatch = contentLower.indexOf(searchTerm);
                    const score = matches + (firstMatch < 200 ? 0.5 : 0);
                    
                    results.push({{
                        filename: filename,
                        content: content,
                        score: score
                    }});
                }}
            }}
            
            results.sort((a, b) => b.score - a.score);
            
            if (results.length === 0) {{
                resultsDiv.innerHTML = `<div class="no-results">No documents found</div>`;
                return;
            }}
            
            let html = `<div style="margin-bottom: 20px; color: #666;">${{results.length}} documents found</div>`;
            
            results.slice(0, 8).forEach(result => {{
                const highlighted = highlightText(result.content, query);
                html += `
                    <div class="result">
                        <div class="doc-name">${{result.filename}}</div>
                        <div class="doc-content">${{highlighted}}</div>
                        <div class="score">Relevance: ${{result.score.toFixed(1)}}</div>
                    </div>
                `;
            }});
            
            resultsDiv.innerHTML = html;
        }}
        
        function highlightText(text, query) {{
            if (!query) return text;
            const regex = new RegExp(`(${{query.replace(/[.*+?^${{}}()|[\\]\\\\]/g, '\\\\$&')}})`, 'gi');
            return text.replace(regex, '<span class="highlight">$1</span>');
        }}
        
        document.getElementById('searchInput').addEventListener('input', function(e) {{
            const query = e.target.value;
            if (query.length > 2) {{
                performSearch(query);
            }} else if (query.length === 0) {{
                document.getElementById('results').innerHTML = '<div class="no-results">Enter a search term above to find relevant legal documents</div>';
            }}
        }});
        
        document.getElementById('searchInput').addEventListener('keypress', function(e) {{
            if (e.key === 'Enter') {{
                performSearch(e.target.value);
            }}
        }});
    </script>
</body>
</html>"""
    
    return html

if search_engine.documents:
    html_content = create_html_interface()
    with open("search.html", "w", encoding="utf-8") as f:
        f.write(html_content)
    webbrowser.open("search.html")