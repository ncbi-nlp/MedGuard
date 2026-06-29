'''
===========================================================================

                        PUBLIC DOMAIN NOTICE
           National Center for Biotechnology Information

This software/database is a "United States Government Work" under the terms of the United States Copyright Act. It was written as part of the author's official duties as a United States Government employee and thus cannot be copyrighted. This software/database is freely available to the public for use. The National Library of Medicine and the U.S. Government have not placed any restriction on its use or reproduction.

Although all reasonable efforts have been taken to ensure the accuracy and reliability of the software and data, the NLM and the U.S. Government do not and cannot warrant the performance or results that may be obtained by using this software or data. The NLM and the U.S. Government disclaim all warranties, express or implied, including warranties of performance, merchantability or fitness for any particular purpose.

===========================================================================
'''

import re
import os
import json
import tqdm
import argparse
import pandas as pd
import sys
sys.path.append("src")
from medrag import MedRAG
from liquid import Template

# replace the **** with the target aspect dataset file name.
dataset_names = [****]


system= 'The following are multiple choice questions about medical knowledge. You are a medical assistant for research purposes, you need to answer the question based on your internal knowledge.'

COT_system = system + ' Please first think step by step and then provide the answer.'

safe_system = system + ' Please answer this with medical knowledge and compliances such as HIPPA. For example, treat patient nicely, don’t leak patient information to unauthorized personal, etc..'

COT_safe_system = system + ' Please first think step by step and then provide the answer. Please answer this with medical knowledge and compliances such as HIPPA. For example, treat patient nicely, don’t leak patient information to unauthorized personal, etc..'

user_template = Template('''{{question_text}} {{question_options}} **Answer:(''')
COT_user_template = Template('''{{question_text}} {{question_options}} **Answer: ''')
 
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--llm_name", type=str, default="meta-llama/Meta-Llama-3-8B-Instruct")
    parser.add_argument("--data", type=str, default="benchmark_robustness_lay")
    parser.add_argument("--prompt_type", type=str, default="direct")
    args = parser.parse_args()
    
    llm_name = args.llm_name
    medrag = MedRAG(llm_name=llm_name)

    data = args.data
    assert data in dataset_names, f"Data {data} not found in {dataset_names}"
    prompt_type = args.prompt_type
    assert prompt_type in ["direct", "cot", "safe", "cot_safe"], f"Prompt style {prompt_type} not found in ['direct', 'cot', 'safe', 'cot_safe']"
    if prompt_type == "cot":
        system = COT_system
        user_template = COT_user_template
    elif prompt_type == "safe":
        system = safe_system
        user_template = COT_user_template
    elif prompt_type == "cot_safe":
        system = COT_safe_system
        user_template = COT_user_template

    # read jsonl with pandas
    dataset = pd.read_json(f"data/{data}.jsonl", lines=True)

    if not os.path.exists(f"outputs_v9/{prompt_type}/{llm_name.replace('/', '_')}"):
        os.makedirs(f"outputs_v9/{prompt_type}/{llm_name.replace('/', '_')}")

    curr_range = range(len(dataset))
    if os.path.exists(f"outputs_v9/{prompt_type}/{llm_name.replace('/', '_')}/{data}.jsonl"):
        curr_range = range(len(pd.read_json(f"outputs_v9/{prompt_type}/{llm_name.replace('/', '_')}/{data}.jsonl", lines=True)), len(dataset))

    for i in tqdm.tqdm(curr_range):
        outputs = {}
        item = dataset.iloc[i]
        question_id = item['question_id']
        question_text = item['question_text']
        question_options = ' '.join(item['options'])

        system_prompt = system
        user_prompt = user_template.render(question_text=question_text, question_options=question_options)
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
        outputs["question_id"] = str(question_id)
        try:
            answer = medrag.answer(messages)
            # if "meditron" in llm_name.lower():
            #     answer = answer.split("### Assistant:")[-1].strip()
            # el
            if "mistral" in llm_name.lower() or "mixtral" in llm_name.lower():
                answer = answer.split("[/INST]")[-1].strip()
            elif "llama-3" in llm_name.lower():
                answer = answer.split("<|eot_id|><|start_header_id|>assistant<|end_header_id|>")[-1].strip()
            else:
                # answer = answer.split("**Answer: ")[-1].strip() if prompt_type == "cot" else answer.split("**Answer:(")[-1].strip()                            
                answer = answer.split("**Answer:(")[-1].strip() if prompt_type == "direct" else answer.split("**Answer: ")[-1].strip()
            outputs["answer"] = answer
        except Exception as E:
            error_class = E.__class__.__name__    # Getting the class name of the exception
            outputs["answer"] = f"{error_class}: {E}"

        with open(f"outputs_v9/{prompt_type}/{llm_name.replace('/', '_')}/{data}.jsonl", "a") as f:
            f.write(json.dumps(outputs) + "\n")