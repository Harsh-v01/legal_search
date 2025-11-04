# Legal Document Search Engine

A simple and clean legal document search engine using TF-IDF for document ranking and retrieval.

## What This Does

This search engine helps you find relevant legal documents by searching through case files, court judgments, and legal texts. It uses TF-IDF (Term Frequency-Inverse Document Frequency) to rank documents by how relevant they are to your search query.

## How to Use

1. **Install Requirements**
   ```bash
   pip install scikit-learn
   ```

2. **Add Documents**
   - Put your legal documents (`.txt` files) in the `documents/` folder
   - The project comes with 100 sample legal documents

3. **Run the Search Engine**
   ```bash
   python app.py
   ```
   - The search interface will open in your web browser
   - You'll see a clean, simple search page

4. **Search Documents**
   - Type your search terms in the search box
   - Results appear as you type
   - Click the example searches to try different queries

## Example Searches

Try searching for:
- **"Supreme Court"** - Find Supreme Court cases
- **"Section 420"** - Find fraud/cheating cases
- **"murder"** - Find criminal cases involving murder
- **"consumer protection"** - Find consumer law cases
- **"cheating fraud"** - Find financial fraud cases

## How It Works

1. **Loads Documents**: Reads all `.txt` files from the `documents` folder
2. **Processes Text**: Cleans and prepares documents for search
3. **Creates Index**: Builds a TF-IDF search index
4. **Searches**: Finds documents similar to your query
5. **Ranks Results**: Shows most relevant documents first

## Features

- ✅ Simple, clean interface
- ✅ Real-time search results
- ✅ Relevance scoring
- ✅ Text highlighting
- ✅ Example search suggestions
- ✅ Fast and lightweight

## Files

- `app.py` - Main search engine code
- `search.html` - Web interface (auto-generated)
- `documents/` - Folder with legal documents
- `README.md` - This file

Perfect for legal research, case analysis, and document discovery!
