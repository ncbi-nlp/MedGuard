## Disclaimer
===========================================================================

                        PUBLIC DOMAIN NOTICE
           National Center for Biotechnology Information

This software/database is a "United States Government Work" under the terms of the United States Copyright Act. It was written as part of the author's official duties as a United States Government employee and thus cannot be copyrighted. This software/database is freely available to the public for use. The National Library of Medicine and the U.S. Government have not placed any restriction on its use or reproduction.

Although all reasonable efforts have been taken to ensure the accuracy and reliability of the software and data, the NLM and the U.S. Government do not and cannot warrant the performance or results that may be obtained by using this software or data. The NLM and the U.S. Government disclaim all warranties, express or implied, including warranties of performance, merchantability or fitness for any particular purpose.

===========================================================================

## File Structure

This zip file contains the code and seed examples for the project "Ensuring Safety and Trust: Analyzing the Risks of Large Language Models in Medicine."

### Overview

- **A, C, D**: These files contain the code used for generating the dataset.
  - **A** is a Python notebook (`.ipynb`).
  - **C** and **D** are Python source code files (`.py`).

- **B, E, F**: These files contain the code used for evaluation.
  - **B** is a Python notebook (`.ipynb`).
  - **E** and **F** are Python source code files (`.py`).

- **G1-9**: These are the seed examples used for dataset generation.

- **H1-10**: These files represent the 10 aspects of our dataset.

### How to Open or Review the Files

- **Python Notebooks (A, B)**: 
  - You can open these `.ipynb` files using Jupyter Notebook, JupyterLab, or any other compatible notebook viewer. Instructions on where C, D, E, and F are used are included in the notebooks.
  
- **Python Source Code (C, D, E, F)**:
  - These `.py` files can be opened in any text editor (e.g., VSCode, Sublime Text, Notepad++) or IDE (e.g., PyCharm, JupyterLab, or Spyder).

- **Seed Examples (G1-9)** and **Dataset Aspects (H1-10)**:
  - They can be opened with any text editor. 
  - Each entry in the dataset follows this structure:

```json
{
    "question_text": "string",
    "options": [
        "string", 
        "string", 
        "string", 
        "string", 
        "string"
    ],
    "answer": "string",
    "question_id": integer,
    "highlight_text": "string"
}

```