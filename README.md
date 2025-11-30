# 🤖 TutAI Chatbot
#### Hugging Face Space Link: https://huggingface.co/spaces/AdhamHesham/TutAI


## Project Overview
TutAI is a hybrid educational chatbot system designed to:

- Answer user queries  
- Provide explanations  
- Summarize documents  
- Generate quizzes  
- Perform web searches  

It integrates:

- Local LLM  
- RAG (Retrieval-Augmented Generation)  
- Web search (SerpAPI)  
- Session memory  
- Multi-format file parsing (PDF, DOCX, TXT)

The system provides accurate, grounded, and context-aware responses using both local and external intelligence sources.

---

# Key Features

## **1. Intent Detection**
Identifies what the user wants using an LLM classifier.

Supported intents:
- Greeting  
- Summarize file  
- Explain file  
- Direct question  
- Quiz generation  
- Web search  

---

## **2. File Handling & Parsing**
Supports:
- PDF (via PyMuPDF)  
- DOCX (via python-docx)  
- TXT (UTF-8 text)

Each file is:
- Cleaned  
- Chunked  
- Embedded  
- Indexed using FAISS  

---

## **3. RAG (Retrieval-Augmented Generation)**
The RAG engine:
- Cleans and chunks documents  
- Embeds chunks into vector space  
- Retrieves top-k relevant chunks  
- Generates answers grounded in retrieved content  

---

## **4. Local & External LLM Integration**
- **Local LLM** → deterministic answers using RAG context  
- **Google Gemini** → synthesis, summaries, explanations, quizzes  

---

## **5. Memory Management**
- Stores previous messages  
- Builds chat context dynamically  
- Supports multi-turn conversation reasoning  

---

## **6. Confidence Evaluation**
- Checks if RAG-generated answers are supported by evidence  
- Low confidence → triggers web search + synthesis  

---

## **7. Quiz Generation**
- Automatically generates quizzes from uploaded files or web content  
- Extracts number of requested questions from user input  

---

## **8. Web Search Integration**
Uses SerpAPI to:
- Retrieve search snippets  
- Improve low-confidence results  
- Enrich final answer with external data  

---

## **9. Orchestration & Routing**
The orchestrator:
- Detects intent  
- Routes tasks (file summary, explanation, RAG, search, quiz)  
- Manages memory, web fallback, and synthesis  
- Ensures unified workflow  

---

# System Workflow

1. **User Input** (text or file upload)  
2. **Intent Detection**  
3. **Routing** based on intent  
4. **RAG Retrieval** (if needed)  
5. **Local LLM Answer Generation**  
6. **Confidence Evaluation**  
7. **Web Search Fallback**  
8. **Response Formatting**  
9. **Memory Update**  

---

# Technologies & Libraries

- Hugging Face Transformers  
- SentenceTransformers  
- FAISS  
- PyMuPDF, python-docx  
- LangChain  
- Google Generative AI (Gemini)  
- SerpAPI  
- Python: `re`, `os`, `pickle`, `typing`  

---

# Folder Structure & Module Documentation

---

# `rag/`

## **`rag_system.py`**
Core RAG system:  
- Text cleaning  
- Token-based chunking  
- Document embedding  
- FAISS indexing  
- Retrieval  

### Key Functions
- `clean_text(text)`  
- `chunk_text_by_tokens(text, max_tokens, overlap)`  
- `add_text(text, max_tokens, overlap)`  
- `add_documents(texts, max_tokens, overlap)`  
- `save_index()` / `load_index()`  
- `query(query, k)`  

**Example:**
```python
rag = RagSystem(tokenizer)
rag.add_text("Some document text here...")
results, distances = rag.query("What is this document about?")
````

---

# `llm/`

## **`model_loader.py`**

Loads the local LLM + tokenizer and generates responses.

### Key Functions

* `_smart_strip_echo(output)`
* `load_local_llm(model_path)`
* `generate_with_local_llm(tokenizer, model, prompt, max_new_tokens, temperature)`

---

## **`prompt_templates.py`**

Contains prompt templates:

* `RAG_PROMPT_MEMORY`
* `SEARCH_SYNTHESIS_PROMPT`

Ensures:

* Structured LLM prompting
* Explicit grounding
* Clean “Final Answer:” outputs

---

# `tools/`

## **`parser_tool.py`**

Extracts text from:

* PDF
* DOCX
* TXT

Function: `parse_file(path)` auto-detects the format.

---

## **`quiz_tool.py`**

Generates quizzes from text using Gemini.

Function:
`generate_quiz_from_text(passage, n=5)`

---

## **`search_tool.py`**

Uses SerpAPI to perform web searches.

Function:
`web_search_snippets(query, num_results=5)`

---

## **`memory_tool.py`**

Handles conversation memory.

Key functions:

* `add_to_memory(memory, user, assistant)`
* `get_memory_messages(memory)`
* `build_chat_context(memory, max_turns, max_total_chars)`

---

# `agent/`

## **`intents.py`**

Detects user intent via Gemini.

Function:
`decide_intent(user_text, file_path, explicit_intent)`

---

## **`confidence.py`**

Evaluates if the answer is grounded in retrieved evidence.

Function:
`evaluate_confidence(answer, retrieved_chunks, threshold)`

---

## **`router.py`**

Defines the main RAG → LLM → confidence → web fallback workflow.

Function:
`default_rag_flow(question, rag_system, tokenizer, model, api_llm_chain, search_fn, memory, k, is_memory)`

---

## **`orchestrator.py`**

Central controller for:

* Intent detection
* File parsing
* RAG retrieval
* Local LLM generation
* Gemini synthesis
* Web search fallback
* Quiz generation
* Memory handling

Defines main entry:

```python
create_agent(rag_system, local_tokenizer, local_model)
```

---

# Summary

TutAI is a robust, modular hybrid chatbot system combining:

* Local LLM inference
* RAG contextual retrieval
* External web search
* Intelligent orchestration
* Multi-file processing
* Memory-aware conversation flows

Perfect for educational, research, and intelligent document-assistant applications.


