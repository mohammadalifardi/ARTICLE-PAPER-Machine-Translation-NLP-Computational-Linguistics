# Translation Quality Analyzer

A Python-based application for evaluating machine translation quality using reference-based evaluation metrics.

## 1. Project Overview

**Translation Quality Analyzer** is a software project developed to explore the evaluation of translated text using computational methods.

The application provides a user interface built with Streamlit and uses Python-based data processing and evaluation tools. Users can select languages, enter translation text, and evaluate a translation against a reference text.

The project combines concepts from language studies, translation evaluation, and software development. It is intended to support the systematic analysis of machine-translated text rather than relying exclusively on subjective judgments.

## 2. Project Objectives

The main objectives are to:

- Develop a translation evaluation application using Python.
- Explore reference-based translation quality evaluation.
- Apply computational evaluation methods to translated text.
- Provide a user interface for entering translation data.
- Use data processing tools to support evaluation workflows.
- Store relevant application data using SQLite.
- Connect concepts from translation studies with practical programming.

## 3. Technologies Used

| Technology | Role in the Project |
|---|---|
| Python | Main programming language |
| Streamlit | Application interface |
| Pandas | Data processing |
| SacreBLEU | Machine translation evaluation tooling |
| SQLite | Database storage |
| SQL | Database queries and data operations |

These technologies form the project's known technology stack. The exact responsibilities of individual modules and database tables should be documented after reviewing the source code.

## 4. Main Features

### 4.1 Language Selection

The application includes a language selection interface for working with translation-related inputs.

The supported languages and their exact configuration should be confirmed from the implementation before being listed individually.

### 4.2 Text Input

Users can enter text through the application interface for translation evaluation.

### 4.3 Reference-Based Evaluation

The project supports evaluating a candidate translation against a reference translation.

In reference-based evaluation, the candidate translation is compared with a reference text using computational metrics. The resulting scores provide quantitative evidence about certain aspects of translation similarity.

A reference-based score does not, by itself, establish that a translation is fully accurate, natural, or appropriate for its context.

### 4.4 Translation Evaluation with SacreBLEU

The project uses SacreBLEU as part of its translation evaluation workflow.

SacreBLEU provides standardized implementations of machine translation evaluation metrics. The exact metrics, configuration, tokenization settings, and output displayed by this application should be confirmed from the source code before they are documented as implemented features.

### 4.5 Data Processing with Pandas

Pandas is included in the project's technology stack for working with structured data.

The precise data structures and processing operations used by the application should be described after reviewing the implementation.

### 4.6 SQLite Database

The project uses SQLite for database storage.

The specific records stored, database schema, and persistence behavior should be verified from the database code before making more detailed claims.

## 5. General Evaluation Workflow

The project's documented workflow can be summarized as follows:

1. Open the application interface.
2. Select the relevant language options.
3. Enter the translation text and its reference, as required by the evaluation workflow.
4. Run the available evaluation functionality.
5. Review the resulting evaluation output.
6. Use the results as quantitative evidence when examining translation quality.

This describes the general workflow. Exact field names, validation rules, result displays, and database operations depend on the final implementation.

## 6. Understanding Reference-Based Evaluation

Reference-based machine translation evaluation compares a system-generated translation with one or more reference translations.

Metrics such as BLEU quantify aspects of textual overlap between candidate and reference translations. Such metrics can be useful for comparing outputs under consistent evaluation conditions.

However, a metric score should not be interpreted as a complete measure of translation quality. A translation may communicate the intended meaning correctly while using wording different from the reference. Conversely, a translation with substantial textual overlap may still contain semantic or contextual errors.

For this reason, evaluation results should be interpreted in the context of the language pair, reference quality, evaluation settings, and intended use.

## 7. Technical Scope

The confirmed technical scope of this project includes:

- A Python-based translation evaluation application.
- A Streamlit user interface.
- Language selection and text input.
- Reference-based evaluation functionality.
- The use of SacreBLEU in translation evaluation.
- Pandas for data processing.
- SQLite and SQL for database-related operations.
- Testing of the implemented evaluation metrics, as reported during project development.

The exact list of metrics, test cases, database schema, and application architecture should be added only after inspecting the corresponding source files.

## 8. Skills Demonstrated

The project provides practical experience in the following areas:

### Programming and Application Development
- Python programming
- Building an interactive application with Streamlit
- Organizing a language-related software workflow

### Data and Database Concepts
- Working with Pandas
- Using SQLite for data storage
- Working with SQL-based database operations

### Language Technology
- Machine translation evaluation
- Reference-based evaluation concepts
- Use of SacreBLEU
- Understanding the distinction between quantitative evaluation and broader translation quality

### Interdisciplinary Application
The project connects a background in English Translation with practical software development and computational approaches to language analysis.

## 9. Project Status

The project has been developed, and its evaluation metrics have been implemented and tested, according to the project development record.

Before public release, the source code should be reviewed to document the exact metrics, test coverage, supported languages, database behavior, and installation requirements.

No claim is made here that the application uses neural networks, trains a machine learning model, performs automatic semantic evaluation, or supports every language pair.

## 10. Limitations

The following limitations are important when interpreting the project's purpose:

- Reference-based metrics depend on the quality and suitability of reference translations.
- A single numerical score cannot capture every aspect of translation quality.
- Lexical similarity does not guarantee semantic accuracy.
- Evaluation results may vary depending on metric configuration and language-specific characteristics.
- The application's exact language coverage and metric configuration must be verified from its implementation.

These are general considerations for reference-based translation evaluation, not claims that a particular defect has been identified in this application.

## 11. Potential Future Improvements

Possible future enhancements include:

- Documenting the exact metrics and evaluation settings.
- Adding a reproducible set of test examples.
- Comparing multiple evaluation metrics on the same translations.
- Supporting multiple reference translations where appropriate.
- Adding carefully selected human evaluation examples.
- Improving result visualization.
- Documenting database structure and data retention.
- Adding automated tests for evaluation functions.
- Providing reproducible installation and usage instructions.

These items are proposed improvements and should not be interpreted as existing features.

## 12. Installation and Execution

The installation procedure should be finalized after checking the project's actual files and dependency versions.

A typical Python application setup may require:

1. Installing a compatible version of Python.
2. Creating and activating a virtual environment.
3. Installing the dependencies specified by the project.
4. Configuring any required database or application settings.
5. Launching the Streamlit application using its actual entry-point file.

The exact launch command and dependency list should be taken from the project itself. Do not assume a particular entry-point filename or dependency version without checking the source code.

## 13. Recommended Repository Structure

The following is a suggested documentation structure, not a claim about the project's current directory layout.

```text
02_Translation_Quality_Analyzer/
├── README.md
├── requirements.txt
├── screenshots/
├── tests/
└── source_code/
```

Keep only the files and folders that actually exist or that you intentionally create. If the application already has a different directory structure, document the real structure instead.

## 14. Suggested Supporting Materials

For a professional portfolio, consider including:

- A screenshot of the main application interface.
- A screenshot showing the language selection and text input.
- A screenshot of an actual evaluation result.
- A small example containing a candidate translation and its reference.
- A verified list of implemented metrics.
- A brief explanation of how to interpret the scores.
- Installation instructions tested on a clean environment.
- A repository link, once the source code has been published.

Use real application screenshots and actual outputs. Do not create illustrative scores and present them as results produced by the application.

## 15. Academic Relevance

Translation Quality Analyzer demonstrates an interdisciplinary application of programming to a problem in translation studies.

It is relevant to areas such as:

- Natural Language Processing (NLP)
- Machine Translation
- Translation Technology
- Computational Linguistics
- Language Technology
- Translation Quality Evaluation

The project can help demonstrate preparation for graduate study that combines language expertise with computing. Its strongest academic value will come from transparent documentation, reproducible examples, and a clear explanation of what the evaluation metrics measure and what they cannot measure.

## 16. Project Information

**Project name:** Translation Quality Analyzer

**Project category:** Language Technology / Translation Evaluation

**Primary language:** Python

**Interface framework:** Streamlit

**Evaluation tooling:** SacreBLEU

**Data processing:** Pandas

**Database:** SQLite

**Query language:** SQL

**Source code:** Add the repository URL when available.

## 17. License

Specify a license before publishing the source code publicly. Do not claim an open-source license unless one has actually been selected and included in the repository.
