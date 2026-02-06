# CoBRA-dataset
Dataset Generation for the Paper "Unveiling the Learning Trajectories of Logical Reasoning in Large Language Models"

## Theoretical Foundation

Our dataset construction is grounded in the mathematical framework described in the accompanying paper. Formally, we define:

Let \( C = \{c_1, c_2, \dots, c_n\} \) be a finite set of "quaternionic" colors. We define a binary operation:

\[
\otimes : c_i \times c_j \to c_k,
\]

such that for any \( c_i, c_j \in C \), the composition \( c_i \otimes c_j \) yields another element in \( C \). The specific binary combination rules are detailed in Appendix A of the paper. Crucially, this operation exhibits two key properties:

1.  **Non-commutativity**:
    \[
    c_i \otimes c_j \neq c_j \otimes c_i, \quad \forall i \neq j,
    \]

2.  **Non-associativity**:
    \[
    (c_i \otimes c_j) \otimes c_k \neq c_i \otimes (c_j \otimes c_k), \quad \exists i, j, k.
    \]

## Reasoning Process Formalization

The problem-solving process requires strict left-to-right computation. Given a sequence of colors \( S = [c_1, c_2 \dots c_n] \) of length \( n \), the computational process is formalized as:

\[
\begin{aligned}
s & \to (c_1 \otimes c_2) \otimes c_3 * \otimes * c_n \\
  & \to (c_{\text{ans}}^{1,2} \otimes c_3) * \otimes * c_n \\
  & \vdots \\
  & \to c_{\text{final}}
\end{aligned}
\]

## Complexity Modulation

Task complexity is systematically modulated by varying sequence length \( n \). When processing sequences of length \( N \), the model performs exactly \( N - 1 \) reasoning iterations.

# 📁 File Structure & Description
### Core Code File
| File Name | Description |
|-----------|-------------|
| `data_gen.py` | The core script for generating training and test datasets. This script implements the full pipeline of logical reasoning dataset construction, including data sampling, logical rule encoding, answer generation, and format standardization for both CoT (Chain-of-Thought) and SFT (Supervised Fine-Tuning) scenarios. |

### Pre-generated Dataset Directories
| Directory Name | Description |
|----------------|-------------|
| `test_cot` | Contains pre-generated **CoT-style test datasets** for evaluating LLMs' logical reasoning capabilities with step-by-step reasoning prompts. The data follows the format required for chain-of-thought evaluation, including reasoning paths and final answers. |
| `test_sft` | Contains pre-generated **SFT-style test datasets** for standard supervised fine-tuning evaluation. The data is formatted as direct question-answer pairs without explicit reasoning steps, suitable for baseline performance testing. |
| `train_data` | Contains pre-generated **training datasets** for both CoT and SFT paradigms. This directory includes structured logical reasoning samples (covering different reasoning types/difficulty levels) to support model fine-tuning for logical reasoning tasks. |

## 🚀 Quick Start
### 1. Generate Custom Datasets

You can modify the `rules` and `balls` variables in the source code to adjust the complexity of the rules.

```bash
balls = ['红', '黄', '蓝', '绿']
rules = {
  "红红":"黄",
  "红黄":"蓝",
  "红蓝":"绿",
  "红绿":"蓝",
  "黄蓝":"红",
  "黄绿":"红",
  "黄红":"绿",
  "黄黄":"蓝",
  "蓝蓝":"黄",
  "蓝绿":"红",
  "蓝红":"黄",
  "蓝黄":"绿",
  "绿蓝":"红",
  "绿绿":"黄",
  "绿红":"蓝",
  "绿黄":"绿",
}
```
You can adjust the sequence length by modifying the `balls_num` parameter in the source code. To generate the data, simply run the script:

```bash
python data_gen.py
```