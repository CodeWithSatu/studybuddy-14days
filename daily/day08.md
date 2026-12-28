
# Day 8 – Load Documents and Summarise Them

## Objective
Learn how to load PDF, web and text documents using LangChain and build Stuff and Map-Reduce summarisation workflows.

## 1. Document Loading

Loaded three documents related to Artificial Intelligence and Machine Learning.

| Document | Loader | Documents Loaded |
|---|---|---:|
| Machine Learning PDF | PyPDFLoader | 8 |
| Large Language Model Wikipedia page | WebBaseLoader | 1 |
| AI & ML Notes | TextLoader | 1 |

### Metadata observations
- PDF: Included source, page number, total pages and document title.
- Web page: Included source URL, title and language.
- Text file: Included source filename.

A LangChain Document contains page_content (the actual text) and metadata (information about its source).

## 2. Stuff Summarisation

Used the Stuff method to summarise the first 8,000 characters of the Large Language Model Wikipedia page.

### Summary
- Large Language Models are neural-network-based programs trained on large amounts of text.
- They use pre-training and fine-tuning to learn and follow instructions.
- Most modern LLMs use the Transformer architecture.
- They are used in chatbots, translation and automated text generation.
- Challenges include bias, hallucinations and unsafe outputs.

**Execution time:** 0.84 seconds

**LLM calls:** 1

## 3. Map-Reduce Summarisation

Used the Map-Reduce method to summarise all 8 pages of the Machine Learning PDF.

### Summary
- Machine Learning enables computers to learn patterns from data.
- It is used in voice assistants, recommendations and medical applications.
- ML can improve productivity, reduce costs and save energy.
- Challenges include fairness, privacy, safety and transparency.
- Clean data, digital skills and responsible policies are important for ML development.

**Execution time:** 6.05 seconds

**LLM calls:** 9 (8 Map calls + 1 Reduce call)

## 4. Stuff vs Map-Reduce

| Criteria | Stuff | Map-Reduce |
|---|---|---|
| Input | First 8,000 characters of webpage | All 8 PDF pages |
| LLM calls | 1 | 9 |
| Execution time | 0.84 seconds | 6.05 seconds |
| Best suited for | Short documents | Longer documents |

### Observations

Stuff summarisation was faster because it processed the content in a single LLM call.

Map-Reduce required more time because it first summarised each PDF page separately and then combined the individual summaries into a final summary.

The two summaries covered different documents, so their content completeness cannot be directly compared. However, Map-Reduce processed the entire PDF, whereas Stuff used only the selected portion of the webpage.

## 5. Key Learnings

- Learned how LangChain Document objects store text and metadata.
- Used PyPDFLoader, WebBaseLoader and TextLoader.
- Understood the difference between Stuff and Map-Reduce summarisation.
- Learned how to process multiple document pages.
- Compared summarisation speed and LLM API calls.

## Conclusion

Successfully loaded PDF, web and text documents and implemented two summarisation workflows using LangChain. Stuff was faster for short content, while Map-Reduce allowed the processing of a longer document page by page.
